---
name: interactive-tutorial-builder
description: Build or refactor browser-based interactive technical tutorials with continuous reading, fast knowledge lookup, prerequisite sequencing, actionable exercise feedback, evidence-backed progress, responsive accessibility, and content/runtime/browser/pedagogy verification. Use for web-based coding courses or hands-on browser labs, including static reading editions; not for documentation without a learning contract, PDF-only books, CLI/notebook/hardware labs, or standalone UI mockups. 构建或重构浏览器交互式技术教程，覆盖阅读与查阅、练习反馈、证据进度、移动无障碍与验收。
---

# Interactive Tutorial Builder

Build a coherent learning system with a clear path to acquiring a capability and a fast path to finding an explanation. Preserve the target project's stack, content ownership, brand and working learning features unless the user requests a change.

构建可验证的浏览器交互式技术教程。长读有连贯上下文，查阅直达知识点，练习有具体反馈，进度能说明证据。沿用目标项目的技术栈与有效设计。

## Inspect Before Designing

Read the source material, course model, generator, runtime, navigation, tests and evidence. Identify the learner's starting knowledge, observable target capability, authoring source versus generated output, and which interactions are static, simulated, locally executed or backed by a real service.

Before refactoring, walk four paths in a representative lesson with reading, practice and feedback:

- First learning: find the recommended start, understand the goal and identify the next useful action.
- Targeted lookup: search a precise term, reach its explanation, then return to the earlier location.
- Recovery: make an incorrect attempt, understand the reason, get help and retry without losing work.
- Return visit: resume the reading position and distinguish reading, self-check and verified execution.

Record obstacles and designs worth retaining. If no running lesson exists, label a rule-based walkthrough as such and reserve actual interaction claims for a served candidate. For changes crossing curriculum data, generator, runtime and learner UI, write a project-local spec and task list first. Keep source edits, generated artifacts and evidence distinct.

## Establish The Learning Contract

Model prerequisites before ordering pages. Each unit declares a focused capability, reused knowledge, learner action and evidence of success. Recommend prerequisites and link to them; gate an action only when it genuinely depends on an unmet requirement.

Read [references/learning-design.md](references/learning-design.md) to define the curriculum graph, match tasks to capabilities, design feedback and assistance, and set the progress contract. Align the scenario, mechanism, example, exercise, feedback and proof around the same technical object. Choose the relevant learning actions (observe, predict, change, run, explain, debug or transfer) without prescribing a universal number of steps.

When integrating platform releases, screenshots or newly discovered features, read [references/content-refresh.md](references/content-refresh.md). Audit mechanism depth, preserve provenance and connect additions to existing units.

## Design Reading And Navigation Around The Task

Read [references/reader-design.md](references/reader-design.md) for continuous reading, visual hierarchy, directory views, deep links, search, resume, responsive layout and keyboard/focus contracts. Orient the learner on the first screen with current location, intended capability and next useful action. Use continuous prose by default; introduce panes or persistent navigation only where useful. Keep at most one emphasized action per state.

Keep canonical course order distinct from directory grouping. Only explicit entry into a named alternate path changes previous/next. Search must reach the matching section, without revealing hidden solutions, and Back must recover the reading context. Resolve a valid explicit deep link before a valid local position, then use the recommended start.

Preserve the existing brand and themes. If the learner or course author selects the teal light theme, use [assets/teal.css](assets/teal.css) as a reader-scoped base and verify the actual component backgrounds. For a standalone palette audit, use the $tutorial-color-design skill if installed.

For mobile static reading or publishing, read [references/mobile-static-publishing.md](references/mobile-static-publishing.md). Keep one persistent entry per action at each breakpoint, split monolithic data, lazy-load heavy engines, preserve subpath links and apply the static-mode and P0–P2 release gates.

## Build A Thin Vertical Slice

Before scaling, implement representative beginner, failure/debugging, real-runtime (when available) and cross-unit return paths. For executable exercises:

- require the starter to demonstrate the intended failure or incomplete behavior and the reference solution to pass trusted tests;
- keep learner-visible examples separate from hidden acceptance tests;
- provide specific feedback and a next experiment, preserve drafts and distinguish environment faults from wrong answers;
- bind successful runs to the unit, submitted content and verifier version; add expiration or nonce policy across sessions, devices, users or security boundaries.

Keep local actions (run, check, hint, pane switch) in context. Intentional deep-link navigation updates the URL and destination focus. Persist drafts and position where useful; ignore stale results against newer drafts.

Use one state contract across exercise, directory and progress. Distinguish historical success, latest attempt and current draft, assistance and the evidence type (read, static self-check, verified run). A correct assisted retry is practice evidence; it does not establish independent mastery.

## State Runtime Capabilities Honestly

Define an adapter boundary for each executable domain. Report whether evidence comes from a static parser, fake provider, local trusted subset, operating-system sandbox, container, remote sandbox or real service. Show unavailable or limited execution before the learner chooses Run; offer usable actions such as copying code or configuring a runner. Use the actual capability, not a simulated pass, for a completion claim.

Bound input, output, time, concurrency, filesystem, network, process cleanup and dependency access in proportion to execution risk. Report missing isolation. A click, route visit, local flag or unverified saved value cannot prove execution.

## Verify Four Independent Layers

Read [references/acceptance-and-evidence.md](references/acceptance-and-evidence.md) before implementing acceptance or claiming completion. Verify the applicable layers separately against the same candidate:

1. Content: schema, prerequisites, identifiers, examples, answer keys, feedback and coverage.
2. Runtime: learner submission, starter failure, solution success, realistic errors, limits, cleanup and proof binding.
3. Browser: responsive reading, search/Back, navigation, keyboard/focus, persistence and feedback/retry/progress paths.
4. Pedagogy: prerequisite gaps, cognitive load, authentic tasks, distractors, hint dependency, independent practice and transfer.

For a declared static-only release without real execution, verify content, browser and applicable pedagogy, and record runtime as not applicable outside the passing manifest. Where real execution is promised but untested, unavailable or failed, report unverified or failed according to the actual result. Claim full four-layer acceptance only when all four required layers have genuinely passed on the same candidate.

Record actual actions and observable results. Keyboard traps, false completion claims and broken core learner paths block release. Use `scripts/verify_tutorial_evidence.py` when adopting the documented manifest; its integrity checks do not establish teaching effectiveness.

Scale independent review to the size and risk of the course. Report what changed, supported learner paths, evidence and limitations. State untested layers or scenarios explicitly and reserve learning-outcome claims for actual learner evidence.
