from __future__ import annotations

import importlib.util
import re
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).parents[1]


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


CHECKER = load("check_repository", ROOT / "scripts/check_repository.py")
VALIDATOR = load("validate_skill", ROOT / "scripts/validate_skill.py")


class RepositoryChecksTest(unittest.TestCase):
    def test_detects_local_paths_in_binary_data(self):
        errors = CHECKER.scan_data("artifact.bin", b"\x00/App" + b"lications/workspace/private\x00")
        self.assertTrue(any("local absolute path" in error for error in errors))

    def test_detects_common_token_families(self):
        samples = (
            b"github" + b"_pat_ABCDEFGHIJKLMNOPQRSTUVWXYZ123456",
            b"sk" + b"-proj-ABCDEFGHIJKLMNOPQRSTUVWXYZ123456",
            b"xox" + b"b-1234567890-ABCDEFGHIJKLMNOPQRSTUVWXYZ",
        )
        for sample in samples:
            with self.subTest(sample=sample):
                self.assertTrue(CHECKER.scan_data("secret.txt", sample))

    def test_current_skill_structure_is_valid(self):
        for name in ("interactive-tutorial-builder", "tutorial-color-design"):
            with self.subTest(name=name):
                self.assertEqual([], VALIDATOR.validate(ROOT / "skills" / name))

    def test_teal_theme_is_scoped_and_consistent(self):
        css = (ROOT / "skills/tutorial-color-design/assets/teal.css").read_text()
        self.assertEqual(css, (ROOT / "skills/interactive-tutorial-builder/assets/teal.css").read_text())
        selectors = re.findall(r"^\s*([^@{}\n]+)\s*\{", css, re.M)
        self.assertTrue(selectors)
        for selector in selectors:
            self.assertTrue(selector.strip().startswith('[data-tutorial-theme="teal"]'), selector)
        colors = dict(re.findall(r"--reader-([\w-]+): #([0-9a-f]{6});", css))

        def luminance(role):
            channels = [value / 255 for value in bytes.fromhex(colors[role])]
            linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in channels]
            return sum(v * w for v, w in zip(linear, (0.2126, 0.7152, 0.0722)))

        for fg, bg in (
            ("ink", "paper"), ("body", "paper"), ("muted", "rail"),
            ("action", "paper"), ("action", "selected"), ("paper", "hover"),
            ("code-text", "code"), ("error", "error-bg"), ("warning", "warning-bg"),
        ):
            with self.subTest(fg=fg, bg=bg):
                low, high = sorted((luminance(fg), luminance(bg)))
                self.assertGreaterEqual((high + 0.05) / (low + 0.05), 4.5)

    def test_validator_rejects_missing_reference(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = Path(directory) / "demo-skill"
            (skill / "agents").mkdir(parents=True)
            (skill / "SKILL.md").write_text(
                "---\nname: demo-skill\ndescription: Demo skill.\n---\n[missing](references/no.md)\n",
                encoding="utf-8",
            )
            (skill / "agents/openai.yaml").write_text(
                "interface:\n  default_prompt: 'Use $demo-skill.'\n",
                encoding="utf-8",
            )
            errors = VALIDATOR.validate(skill)
            self.assertTrue(any("does not exist" in error for error in errors))

    def test_validator_rejects_invalid_yaml(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = Path(directory) / "demo-skill"
            (skill / "agents").mkdir(parents=True)
            (skill / "SKILL.md").write_text(
                "---\nname: demo-skill\ndescription: [\n---\nBody\n",
                encoding="utf-8",
            )
            (skill / "agents/openai.yaml").write_text(
                "interface:\n  default_prompt: 'Use $interactive-tutorial-builder.'\n",
                encoding="utf-8",
            )
            self.assertTrue(VALIDATOR.validate(skill))


if __name__ == "__main__":
    unittest.main()
