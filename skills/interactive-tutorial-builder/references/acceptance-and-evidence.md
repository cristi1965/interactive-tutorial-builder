# Acceptance And Evidence

Use this reference when implementing a runner, completion policy, browser audit, release gate, or delivery claim.

## Four Acceptance Layers

### Content

Check schema validity, stable unit/section/question/choice identifiers, prerequisite edges, links, code syntax, expected outputs, answer keys by choice ID, feedback, and coverage. Check searchable material against its learner-visible disclosure policy and verify exercise format against the declared capability. Validate meaningful invariants rather than only counting pages.

### Runtime

For a release that promises real execution, execute the exact learner submission path and trusted tests in an isolated workspace appropriate to the risk. Cover:

- intended starter failure or incompleteness;
- reference solution success;
- realistic compile, assertion, timeout, and resource failures;
- bounded input and output;
- process-tree cleanup;
- network, filesystem, and dependency policy;
- stale, expired, replayed, or cross-unit proof rejection.

#### Runtime status and release scope

Declare the scope of each candidate and use the same status in the delivery report:

| Release scope or actual result | Runtime status and allowed claim |
|---|---|
| Real execution is provided and its runtime acceptance was actually performed and passed. | Report the real runtime pass at its declared capability level, with evidence from the candidate. Claim full four-layer acceptance only after content, runtime, browser and pedagogy have all passed against the same candidate. |
| The declared release is static-only and intentionally provides no real execution. | Mark real runtime **Not applicable: this release does not provide an execution runner** in the release summary or a separate scope report. The static edition may ship once content, browser and applicable pedagogy checks pass. Claim only static-scope acceptance. |
| Real execution is promised but was not tested, is unavailable or its tests failed. | Report **Unverified** if execution could not be established or tested, or **Fail** if runtime acceptance failed. Report the cause. A browser-validated fallback does not satisfy the promised runtime acceptance, and a missing or broken runner does not make runtime inapplicable. |

A static host may still support real browser or remote execution. Determine applicability from the declared release capabilities, not the hosting method.

### Browser

Test the actual served candidate using the following learner scenarios. Cover desktop and mobile reading, route/title/directory agreement, keyboard and focus behavior, editor changes, pending states, error recovery, saved drafts, refresh, and the complete learner loop.

For a declared static-only release, test the actual served candidate with execution unavailable. Verify the before-action limitation and working alternatives (copy code or actionable runner setup), reading markers, applicable static self-checks and restored drafts. Record those results under browser acceptance, with applicable content and pedagogy evidence recorded separately. These checks support static-scope acceptance and do not establish a runtime pass.

Accessibility automation is necessary but incomplete. Include heading order, accessible names, focus visibility, hidden-pane focusability, reduced motion, zoom/reflow, and touch target checks appropriate to the product.

### Pedagogy

Use a fresh reviewer or evaluation context to inspect prerequisite gaps, overloaded explanations, analogy accuracy, exercise independence, distractor quality, hint leakage, and whether the target capability can be performed without copying the answer.

Review whether the task produces evidence for the stated capability, including multi-selection or rubric-based reasoning where appropriate. Inspect varied correct positions, stable choice IDs across attempts, stable displayed order within an attempt across retries/refresh, specificity of recovery feedback, and whether assistance and historical/current results are represented accurately.

Automated behavior is a proxy. Human time-on-task, retention, hint dependency, and transfer require actual learner evidence.

## Learner-Path Acceptance

Select representative units that include a long article, a prerequisite, a searchable mechanism/diagram, a practice task with feedback, and a real runner when applicable. Use fresh and returning learner contexts, keyboard and pointer input, supported desktop and narrow/zoomed layouts, and both online and unavailable-runner conditions. Record the exact action, actual observation or artifact, expected result, status and limitations. A rule walkthrough is useful for design review; it is not a browser pass.

| Learner action | Observable pass condition |
|---|---|
| First visit without a saved position; open a recommended unit, then inspect a missing prerequisite. | Recommended start is discoverable; first screen states location, capability and useful action. Prerequisite links work, ordinary browsing remains possible, and any genuine blocking dependency has an actionable reason. |
| Switch from course order to capability grouping or filter entries; move previous/next. If an alternate learning path exists, explicitly enter and exit it. | Plain regrouping/filtering retains the same unit, progress and canonical previous/next destinations. Named alternate path changes order only while active and restores canonical order on exit. |
| From the middle of an article, search a precise term or alias present in a mechanism paragraph, visible diagram node or exercise prompt. Open a result in a folded/lazy-loaded section. | Results show unit, section and a textual excerpt; hidden answers/analyses/tests are absent even when searching their unique text. Target content is revealed, deep link updated and matching target focused and visible. |
| Press browser Back after a result jump, then Forward or reopen the result deep link directly. | Back restores the earlier logical section/scroll and relevant reader/search context rather than the top of the chapter. Forward/direct link reaches the same visible target. Ordinary pane changes or feedback do not add erroneous route jumps. |
| Seed a valid but different saved reading position, then open an explicit valid unit-only link and a valid unit/section deep link in separate trials. Repeat with no deep link, then an obsolete link and unusable/denied storage. | Both valid explicit links take precedence, direct entry without link resumes the valid local position, and invalid state falls back to an available location or recommended start. No blank or blocked reader. |
| With the keyboard, open a modal search/outline from its trigger, Tab and Shift+Tab, press Escape, then repeat using its visible Close. Open it again and activate a search result. | Initial focus is meaningful; background is inert; Tab stays within the active modal and Escape/Close exits it with focus restored to the trigger (or logical successor). Result activation closes the modal and sends focus to its destination. Hidden controls are not in the Tab order. Non-modal controls follow normal focus order. |
| Search, submit a wrong answer or run a check using keyboard or assistive-technology checks. | A short local status reports result count, loading or feedback; error is associated with the affected input, article is not a live region, and ordinary feedback does not unexpectedly move focus or scroll. |
| Select incorrect choices, including missed dependencies in a multi-select when applicable, or submit a broken draft. Request a hint or receive automatic directional feedback, then revise. Refresh during the attempt. | Feedback identifies the mistake and next action, with reasons for selections or omissions. Answers, draft and per-attempt choice order persist. Selection/grading uses stable IDs, assistance is recorded automatically when direction is supplied, and an eventual correct assisted retry does not claim independent mastery. New independent tasks are labeled according to their own evidence. |
| Pass an exercise, edit the draft and submit a later failing or pending version; reload and inspect the exercise, directory and progress panel. | Earlier success stays visible as history, current draft has no pass until its own valid result, and latest attempt is identified (e.g. “此前已通过 · 本次未通过”). All surfaces use the same state and labeled evidence counts. Stale responses cannot mark newer content passed. |
| Mark a lesson read, pass a static self-check, then complete a verified run when supported. Compare progress and reload. | Each action advances only the declared evidence type; UI names reading, static self-check and verified execution separately. A local flag or simulated response cannot upgrade itself to real execution proof. Historical and current states retain their distinct meanings. |
| Open a runner-dependent exercise with the runner absent or unavailable, then trigger a recoverable environment failure if supported. | Availability and limitation are shown before Run, usable copy/setup alternatives exist, environment failure does not grade the learner as wrong, and drafts/history survive. The real-run pass counter is unchanged until a valid trusted result exists. |
| Run starter, reference solution and changed learner content using the applicable runtime. Try stale/cross-unit or expired proofs where relevant. | Starter demonstrates the intended failure, solution passes trusted tests, learner attempt uses the same real submission path, and proof cannot certify another unit or content version. Enforced limits and cleanup match the runtime's declared boundary. |
| At mobile widths and zoom/reflow, open the directory/search and progress (if present), scroll code/table/diagram and reach the last action using touch and keyboard. | One persistent entry for each action at the current breakpoint, page-level horizontal overflow absent, necessary wide regions locally operable, text readable, fixed bars clear controls and visible focus, and final controls reachable. |

Use automated assertions where reproducible (e.g. URL, active element, state derivation, persisted data, network responses and scroll width). Inspect actual visible content, contrast, accessible names and focus order manually or with appropriate assistive technology. Capture screenshots as context for behavior; screenshots and DOM presence alone do not pass an interaction.

Release blockers include a keyboard trap, false or forged completion claims, unusable core learning/lookup/retry/resume paths, lost learner work in routine flows or missing runtime controls where they are required. Resolve them before release. For static deployments, use the [mobile release gate](mobile-static-publishing.md) as well. Document scenario exclusions with reasons and the delivery scope; never mark an applicable untested check as passed.

## Capability Levels

Label runtime claims explicitly:

| Level | What it can support | What it cannot support by itself |
|---|---|---|
| Static parser | Syntax or constrained structural feedback | Real engine semantics or side effects |
| Fake provider | Application boundary and deterministic failure paths | External provider behavior or reliability |
| Local trusted subset | Real compiler/test behavior under stated local limits | Production isolation or distributed behavior |
| OS/container sandbox | Stronger execution isolation under documented policy | Safety beyond configured boundaries |
| Remote sandbox | Hosted isolation and reproducible runtime contract | Production readiness without operational evidence |
| Real service | Integration behavior for the tested environment | Other environments, load levels, or untested failure modes |

## Evidence Manifest

The included verifier accepts a JSON manifest shaped like this:

```json
{
  "version": 1,
  "candidate": {
    "sha256": "<digest of the sorted artifact path and digest records>",
    "artifacts": [
      {"path": "dist/index.html", "sha256": "<file digest>"}
    ]
  },
  "layers": {
    "content": {
      "status": "pass",
      "candidate_sha256": "<candidate digest>",
      "report": "evidence/content.json",
      "report_sha256": "<report digest>"
    },
    "runtime": {"status": "pass", "candidate_sha256": "<candidate digest>", "report": "evidence/runtime.json", "report_sha256": "<report digest>"},
    "browser": {"status": "pass", "candidate_sha256": "<candidate digest>", "report": "evidence/browser.json", "report_sha256": "<report digest>"},
    "pedagogy": {"status": "pass", "candidate_sha256": "<candidate digest>", "report": "evidence/pedagogy.json", "report_sha256": "<report digest>"}
  }
}
```

All paths are relative to the manifest directory. The candidate digest is SHA-256 over sorted UTF-8 records of the form `path`, a NUL byte, the file digest, and a newline. The verifier rejects absolute paths and paths that escape the manifest directory.

Run:

```sh
python3 skills/interactive-tutorial-builder/scripts/verify_tutorial_evidence.py path/to/evidence-manifest.json
```

Each report file must itself be a JSON object containing `status: "pass"` and the same `candidate_sha256`. Passing means the four declared reports exist, declare success, bind the same candidate, and still match their recorded hashes. It does not inspect the reports' methodology or prove their conclusions.

Minimal report body:

```json
{
  "status": "pass",
  "candidate_sha256": "<same candidate digest as the manifest>",
  "checks": [
    {"id": "lookup-return", "action": "Search a term, activate result, press Back", "expected": "Target heading focused; previous section restored", "observed": "<actual observation>", "status": "pass"}
  ],
  "limitations": ["What this report does not prove"]
}
```

Only `status` and `candidate_sha256` are required by the verifier. The project owns the schema and quality of the remaining evidence. Include actual commands/actions, assertions, observations, artifacts and limitations for relevant scenarios.

Manifest v1 requires all four existing layers and a genuine `pass` for each on the same candidate. It does not accept an `n/a` layer status in a passing manifest. For a declared static-only release, record runtime as not applicable in the release summary or separate scope report and publish using the static-scope evidence described above. Do not submit the static-only release as a complete passing v1 manifest. Never supply an empty runtime report, a static fallback check or simulated results as `runtime: pass`. For real execution that was promised but unverified or failed, report that status outside the passing manifest until the required checks succeed.

Example static-scope delivery claim:

> 静态范围验收通过：内容、浏览器和适用教学场景已验证；真实执行不适用（本版本不提供执行器）；未声明完整四层验收通过。
>
> Static-scope acceptance passed: content, browser and applicable pedagogy were verified. Real execution is not applicable because this release provides no runner. Full four-layer acceptance is not claimed.

## Review Scale

- Small, low-risk tutorial: focused content checks, the required runtime checks when real execution is promised, and one browser and applicable pedagogy pass. For static-only releases, use the static-scope checks and report runtime as not applicable outside a passing manifest.
- Multi-route or book-length course: two independent review passes, with the second using a fresh context to find regressions.
- Regulated or safety-relevant subject: qualified domain review and explicit ownership of professional claims.

Any content, runner, UI, or audit change creates a new candidate. Rebuild evidence instead of editing old hashes.

## Claim Discipline

Report each result with its scope:

- “All declared unit schemas passed” is not “the curriculum is complete.”
- “The local runner passed fixed tests” is not “the code is production ready.”
- “No automated accessibility violations were found” is not “the site is fully accessible.”
- “Independent pedagogy review passed” is not “learners will retain and transfer the skill.”

Report passing, unverified, failed and genuinely inapplicable checks with their scope and reasons. Include residual risks and use the runtime and release-scope status defined above consistently in the delivery report.
