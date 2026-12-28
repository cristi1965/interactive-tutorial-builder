# Learning Design Contract

Use this reference when creating or restructuring an interactive technical course.

## 1. Define The Learner Delta

Write the learning contract before the page outline:

| Field | Question |
|---|---|
| Starting capability | What can the learner already explain or execute without help? |
| Target capability | What observable task should they complete independently? |
| Prerequisites | Which concepts and operations must already be available? |
| Authentic context | Where does this capability matter in a real system? |
| Success evidence | What artifact, behavior, test, or explanation demonstrates it? |
| Boundary | What will this lesson deliberately not claim or teach? |

Use observable verbs. “Understand concurrency” is not testable; “identify a race, reproduce it, then make the fixed test pass” is.

## 2. Build A Prerequisite Graph

Represent dependencies explicitly and derive a recommended course order. Missing prerequisites should be visible as recommendations with links; browsing and lookup remain available by default. Gate only the operation whose required knowledge, tool or verified prerequisite is genuinely unavailable, explain why and offer a route to satisfy it. Directory grouping does not change this order; a separately entered, named learning path may define its own progression with an exit.

Check for:

- terms used before introduction;
- exercises requiring syntax or tools not yet practiced;
- an advanced abstraction that hides the mechanism the learner is meant to learn;
- optional branches that silently become mandatory later;
- duplicated units that teach the same rule under different labels.

When refactoring an existing course, retain stable IDs or provide a migration map for saved progress and inbound links.

## 3. Define Each Unit

A useful unit contract contains:

```yaml
id: stable-unit-id
prerequisites: [earlier-unit]
new_capability: one observable capability
reused_knowledge: [known-concept]
context: the problem or failure that creates a reason to learn
mechanism: the accurate rule and its important boundary
actions:
  - observe
  - predict
  - change
  - run
  - explain
  - transfer
proof_policy:
  required: [prediction, changed_run, trusted_test]
  optional: [explanation, transfer]
capability_boundary: local trusted subset, not a production service
```

This is a conceptual contract, not a required serialization format. Adapt it to the project's schema.

The interface can group these actions into fewer tasks. Avoid simultaneous navigation systems that compete for control, such as a chapter outline, step tabs, anchor cards, and completion links all moving the learner independently.

## 4. Use A Graduated Exercise Ladder

Move responsibility from the tutorial to the learner:

1. Read a small example and predict an output or failure.
2. Change one meaningful variable and compare the result.
3. Fill the central operation while scaffolding remains.
4. Diagnose a realistic broken example.
5. Implement a bounded task from a contract and tests.
6. Transfer the rule to a new object or context.

Not every unit needs all six levels. Across a route, however, running prewritten code cannot be the highest level of practice.

Keep changes small enough that feedback points to the new concept. If a lesson introduces several tightly coupled concepts, state why they cannot be separated and provide intermediate checkpoints.

Choose the practice and grading method from the capability and its evidence:

| Capability | Suitable action and evidence |
|---|---|
| Recall or discriminate a rule | Predict or choose between plausible cases and receive a rationale. |
| Evaluate an impact or make a decision | Select multiple relevant consequences or write a structured decision; assess the reasoning, omissions and inappropriate selections. |
| Implement or troubleshoot an operation | Edit a realistic artifact, reproduce a problem and verify the change with tests or an appropriate rubric. |
| Transfer a mechanism | Give a new equivalent scenario with a different object or constraint, without revealing its solution in advance. |

For example, to teach change-impact analysis, present a realistic interface or data-contract change with several upstream and downstream systems. Ask the learner to select the systems and flows needing regression coverage, identify relevant checks, and explain why. Feedback should explain each relevant inclusion, missed dependency and unnecessary test using the actual change and failure mode. An authored rubric can assess multiple valid reasoned decisions. Recognizing a service name alone provides insufficient evidence for this capability.

Use stable IDs for units, questions and choices; grade, store and report choices by ID rather than array position. Across questions vary where correct options appear. When shuffling is appropriate, generate the order once per attempt and retain it through feedback, retries, navigation and refresh, with selections and its permutation or reproducible seed. A new independent attempt can draw a new order. Keep deliberately ordered choices (such as steps in a sequence or options with dependencies) in their intended order.

## 5. Design Feedback And Recovery

Give a specific reason for an incorrect or incomplete attempt, with an actionable next experiment. Progressively disclose:

1. Result: actual versus expected behavior.
2. Location: the smallest relevant choice, file, expression, query, state or step.
3. Concept: the violated rule or invariant.
4. Direction: a next experiment or focused hint before offering the complete answer.

Wrong choices should represent plausible misconceptions and feedback should explain why each selected or missed option matters. Avoid trivia, wording traps and unrelated distractors. For code exercises distinguish a learner's compile/assertion failure from a runner outage, transport failure or other environmental issue. Show the environmental reason, recovery action and a way to preserve/export the current work; do not grade it as incorrect. An older successful result may remain visible while availability is being checked.

Preserve selected answers and source drafts after a failed check, hint, retry, pane switch or recoverable runner failure. Stale async results must be attached to their submitted version and cannot overwrite more recent work. Actions unlock when a failure or cancellation ends; provide reset only as an explicit choice, with confirmation where losing work matters.

### Assistance and independent practice

Record the assistance relevant to each task/attempt, including requested hints, automatically delivered concept or direction guidance, and revealed solutions. A bare result or ordinary diagnostic may simply describe observed behavior; feedback that points toward the approach is assistance even if the learner did not click Hint.

A correct assisted retry can satisfy an appropriately declared practice proof policy. Label it as completed with assistance where relevant. Repeated attempts, solution disclosure or unlimited eventual success do not by themselves establish independent mastery. If the target requires independent performance, use an equivalent fresh task without its answer or directional help, and evaluate the learner's actual action against that requirement. Record the evidence rather than inferring a durable mastery level.

## 6. Use One Progress And Evidence Contract

Record reading, assessment and execution as distinct statements:

| Learner-visible state | Evidence and appropriate meaning |
|---|---|
| Read / 已读 | An explicit reading marker or the project's disclosed reading criterion. Local persistence is sufficient for recording it. |
| Static self-check passed / 静态自测通过 | Correctness against an authored non-runtime answer key, rubric or constrained static check. Disclose the grading method and evidence scope while retaining the answer-disclosure policy. |
| Verified execution passed / 真实运行验证通过 | A trusted execution result for the submitted content, unit and verifier version at its declared capability level. |

Display assistance alongside the practice result where relevant (e.g. “静态自测通过 · 已获提示”). A simulation, static check or local reading record cannot supply an execution proof. The dataset may use different internal names, but the labels and aggregation must communicate the actual evidence type and scope.

Track the following separately rather than storing one `completed` flag for every purpose:

- **History**: whether a passed result was recorded, its evidence type, submitted version and assistance. Retain valid historical success when the learner starts a new draft or later fails.
- **Latest attempt**: the submitted version, pending/incorrect/passed/environment-unavailable result and available feedback.
- **Current draft**: content identity and whether that exact content has a valid result under the current check or trusted verifier. Editing after a pass changes it to pending or unchecked; keep the historical evidence. Example: “此前已通过 · 本次待修改”. A subsequent incorrect attempt may be shown as “此前已通过 · 本次未通过”.
- **Availability**: whether actual execution can be attempted now. An outage does not erase valid history. Cached local values may preserve the reading record or a historical result as such; do not present cached or unvalidated proof as current verified execution.

Apply the same derivation to exercises, directory badges, resume views and progress panels. Label counts and denominators by type (read units, passed static checks, verified labs, and required units according to their declared policies). Keep historical results distinct from current attempts in each surface, including after refresh. Completion of a unit follows its specific proof policy, not a generic checkmark.

For a runner-dependent task, disclose unavailable, limited, simulated or static-only execution before the learner tries Run. Offer a concrete alternative such as copying code, a runnable command or configuration instructions, and an independently labeled self-check where appropriate. Enabling a runner later does not convert static activity into verified execution.

## 7. Preserve A Continuous Workflow

Support `read the problem → predict → try → see precise feedback → revise → pass → explain or transfer` with steps appropriate to the task.

- Keep the current unit and relevant editor in view for local actions. Routine task or pane switches preserve the route, scroll and logical focus. Intentional deep-link or cross-unit navigation may change the route and destination focus.
- Return from optional material to the logical source location. Restore position using the reader's precedence rules and keep drafts independently of reading history.
- Persist attempts and drafts where useful; separate saved values from trusted proof. Use stable attempt and submission identities to keep delayed feedback aligned with the submitted content.
- Disable controls only for a specific reason, expose pending/error states, and unlock after failures. Desktop and mobile expose the same learning contract even where layout differs.
- Use a short local status region for results without moving focus on routine feedback.

## 8. Refactor Safely

For an existing tutorial:

1. Map every current unit to its target capability and evidence.
2. Find gaps, duplicates, and out-of-order prerequisites.
3. Choose a representative vertical slice and preserve a legacy entry when the information architecture changes substantially.
4. Change source/generator contracts before generated output.
5. Rebuild and verify the affected route before scaling.
6. Re-run full-course navigation and content checks after global changes.

Visual polish cannot compensate for a broken learning sequence. Fix information architecture, action ownership, and feedback quality first.
