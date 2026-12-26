# Interactive Tutorial Builder · 互动教程构建器

**中文** · 一个用于构建、重构和验收浏览器交互式技术教程的 Codex Skill。把技术材料组织成连贯文章、可运行练习、可检索的知识点和有证据的完成记录。

**English** · A reusable Codex skill for building, refactoring and verifying browser-based technical tutorials, with readable articles, runnable exercises, knowledge search and evidence-backed completion.

## 适用场景 / When to use it

| 中文 | English |
|---|---|
| 将技术文档、代码和课程草稿整理成连贯教程 | Turn technical documents, code and drafts into a coherent tutorial |
| 改进长页面、拥挤目录、难用编辑器和缺少反馈的练习 | Improve long pages, crowded navigation, editors and weak exercise feedback |
| 设计 Go、SQL、Agent 或 API 实验及完成证据 | Design Go, SQL, Agent or API labs with meaningful completion evidence |
| 将平台新功能对应到底层机制、失败处理和验证方法 | Connect platform updates to mechanisms, failure handling and verification |
| 核对内容、执行环境、浏览器体验和教学设计 | Audit content, runtime, browser experience and learning design separately |

本仓库提供工作方法、参考规则和证据校验器。阅读器、搜索、图解播放器和运行服务需在目标项目中实现；这里没有打包一套现成网站。

This repository provides a workflow, references and an evidence verifier. Reader UI, search, diagram playback and execution services are implemented in the target project; this is not a packaged website engine.

不适用于仅 PDF 的书、纯静态文档、CLI/Notebook/硬件实验或单独 UI 视觉稿。领域准确性和真实用户效果仍需对应证据。

Not intended for PDF-only books, static documentation, CLI/notebook/hardware labs or standalone UI mockups. Domain accuracy and real learner outcomes require their own evidence.

## v0.3.0 更新 / What's new

- **移动端静态电子书发布 / Mobile static publishing**（`references/mobile-static-publishing.md`）：完整沉淀纯前端静态书分层架构、手机端 `390px`/`375px` 零溢出适配与统一底部导航栏、首屏资源瘦身（`book-index.json` + 按章分片 + Mermaid/Dagre 懒加载 + WebP/内联 SVG 线框图）、静态模式诚实打卡降级、相对路径死链审计、`gh-pages`/静态云托管双轨发布流程，以及 P0–P2 分级 Playwright 验收门槛。Full playbook for mobile-first static book architecture, unified bottom tabbar, payload slimming, honest static-mode completion fallback, subpath link hygiene, dual-track publishing, and P0–P2 Playwright release gates.

## v0.2.0 更新 / What's new

- **阅读体验 / Reader design**：连续文章、按需分区、双视图目录、知识点搜索、代码高亮、查看答案、图解播放和重点配色。Continuous prose, optional task panes, navigation views, knowledge search, highlighted code, solution access, diagram playback and restrained emphasis.
- **内容更新 / Content refresh**：先核对机制覆盖深度，再把功能补到合适章节。Audit depth before placing new features in the curriculum.
- **证据边界 / Evidence boundaries**：区分截图、客户端观察、后台保证和教学示意。Distinguish screenshots, inspected client behavior, backend guarantees and teaching examples.
- **中英介绍 / Bilingual introduction**：README、技能展示名称与简介提供双语。README and skill display metadata now include Chinese and English.

以上是 Skill 给执行者的指导，不表示这些网页功能已由仓库自带。原有证据格式和校验器接口保持兼容。

These additions guide the implementing agent; they are not bundled UI features. The existing evidence format and verifier interface remain compatible.

## 工作原则 / Principles

1. 先明确起点、目标任务和成功证据，再安排先修关系。Define starting capability, target task and evidence before ordering prerequisites.
2. 场景、机制、例子、修改任务和反馈围绕同一个技术对象。Keep the scenario, mechanism, example, task and feedback about the same object.
3. 页面结构服从阅读任务；不强制每课采用固定步数。Let the reading task determine the UI instead of enforcing a fixed step count.
4. 起始代码应暴露目标问题，参考答案应通过可信测试。The starter should expose the intended problem; the reference solution should pass trusted tests.
5. 点击和本地勾选不等于代码运行证明。Clicks and local checkmarks are not proof of execution.
6. 内容、runtime、浏览器与教学设计分别验收。Verify content, runtime, browser and pedagogy independently.
7. 自动化校验不证明真人保持率或独立迁移能力。Automated checks do not prove retention or independent transfer.

## 与示例项目的关系 / Related projects

| 项目 / Project | 维护范围 / Responsibility |
|---|---|
| [Agent 工程全景](https://github.com/cristi1965/agent-engineering-panorama) | 实际教材、网页、练习、移动端静态发布与配套源码 / The actual textbook, reader, exercises, mobile static site and lab sources |
| [美股与 TradingAgents 交互电子书](https://github.com/cristi1965/us-stocks-tradingagents-book) | 静态电子书 + 零截图内联 SVG 实战工具指南（TreadView Guide）参考实现 / Static interactive book + inline SVG companion handbook reference |
| 本仓库 / This repository | 跨项目复用的构建方法和证据校验 / Reusable authoring guidance and evidence verification |

教程正文与业务代码放在教材仓库；这里只维护通用 Skill，避免两处重复更新同一套内容。其他主题课程可以使用这个 Skill，无需复制教材项目。

Keep course content and business code in the course repository. Maintain generic guidance here so the same curriculum is not edited in two places. Other courses can use this skill without copying the example project.

## 安装 / Installation

推荐固定版本 / Pin a version:

```sh
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo cristi1965/interactive-tutorial-builder \
  --path skills/interactive-tutorial-builder \
  --ref v0.2.0
```

试用主分支可将 `v0.2.0` 改为 `main`。安装器不会覆盖已有目录；升级时先备份并移走旧 Skill，再安装。新的对话中可使用更新版本。

Use `main` instead of `v0.2.0` to try the development branch. The installer does not overwrite an existing directory: back up and move the old skill before upgrading, then start a new conversation.

## 使用示例 / Example prompts

主分支提供独立的[教程色彩设计 Skill](skills/tutorial-color-design/SKILL.md)。安装时使用 `--path skills/tutorial-color-design --ref main`。教程构建器也内置可选墨绿浅色主题，两个 Skill 可单独安装。

Use `$tutorial-color-design` for palette audits or `$interactive-tutorial-builder` for a complete tutorial. Both include the optional teal light theme.

```text
用 $tutorial-color-design 检查这份 HTML 的正文、目录、代码和反馈状态，给出配色建议与对比度。
用 $interactive-tutorial-builder 构建可运行教程，阅读区使用墨绿浅色主题。
```

```text
用 $interactive-tutorial-builder 重构这套 Agent 教程。
保留内容与练习契约，改进连续阅读、知识点搜索和图解，并核对机制深度。

Use $interactive-tutorial-builder to refactor this Agent tutorial.
Preserve content and exercise contracts, improve continuous reading,
knowledge search and diagrams, and audit mechanism depth.
```

```text
用 $interactive-tutorial-builder 把这份平台更新清单整合进教材。
逐项检查已有覆盖，说明对应机制、失败情况与行为验证。

Use $interactive-tutorial-builder to integrate these platform updates.
Audit existing coverage and explain each mechanism, failure case and check.
```

## 文件入口 / Repository map

```text
skills/interactive-tutorial-builder/
  SKILL.md
  assets/teal.css
  agents/openai.yaml
  references/
    learning-design.md
    reader-design.md
    content-refresh.md
    acceptance-and-evidence.md
  scripts/verify_tutorial_evidence.py
skills/tutorial-color-design/
  SKILL.md
  agents/openai.yaml
  assets/teal.css
scripts/
tests/
```

`SKILL.md` 按任务指向详细参考。新增的阅读设计与内容更新参考采用中英对照；原有技术合同及校验器接口以英文维护。

`SKILL.md` routes each task to its relevant reference. The new reader-design and content-refresh references include Chinese and English; existing technical contracts and verifier interfaces remain in English.

证据校验器检查报告完整性、文件摘要与候选版本绑定；不执行课程，也不自动判断教学质量。格式见 [验收与证据合同](skills/interactive-tutorial-builder/references/acceptance-and-evidence.md)。

The verifier checks report completeness, file digests and candidate binding. It does not execute the course or automatically judge teaching quality. See the [acceptance and evidence contract](skills/interactive-tutorial-builder/references/acceptance-and-evidence.md).

## 本地校验 / Local verification

```sh
python3 -m pip install -r requirements-dev.txt
python3 -m unittest discover -s tests -v
python3 scripts/validate_skill.py skills/interactive-tutorial-builder
python3 scripts/check_repository.py
```

CI 使用 Python 3.11。Skill 和证据校验器没有第三方运行依赖；开发校验器使用 PyYAML。发布检查扫描 Git 已跟踪文件，新文件应先加入索引再检查。

CI uses Python 3.11. The skill and evidence verifier have no third-party runtime dependencies; development validation uses PyYAML. Publication checks scan Git-tracked files, so stage new files before running hygiene checks.

## 安全与隐私 / Safety and privacy

公开仓库不收录凭证、浏览器配置、真实用户数据、内部地址、私有源码或未脱敏截图。运行用户代码时，在目标项目约定输入输出、超时、并发、文件、网络、依赖和进程清理边界。

Keep credentials, browser profiles, real user data, internal URLs, private source and unredacted screenshots out of the public repository. Define input/output, timeout, concurrency, filesystem, network, dependency and process-cleanup boundaries in the executing project.

## 版本与许可证 / Version and license

当前版本 / Current version: **v0.2.0**. See [CHANGELOG.md](CHANGELOG.md).

不兼容的合同修改升 major，兼容新增能力升 minor，文档与兼容修正升 patch。

Use major versions for incompatible contract changes, minor for compatible additions and patch for documentation or compatible fixes.

Apache-2.0，仅覆盖本仓库独立编写的 Skill、参考文档与脚本。

Apache-2.0, covering this repository's independently authored skill, references and scripts.
