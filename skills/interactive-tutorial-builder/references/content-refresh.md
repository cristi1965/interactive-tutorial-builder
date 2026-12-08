# Content Refresh / 内容更新与机制覆盖

Use this reference when incorporating a new platform feature, release, codebase observation, job requirement or reader-provided screenshot into an existing tutorial.

## Map feature to mechanism / 从功能找机制

Create a coverage table before adding chapters:

| Feature / 功能 | Existing depth / 现有深度 | Missing mechanism / 缺少机制 | Destination / 位置 | Evidence / 依据 | Validation / 验证 |
|---|---|---|---|---|---|
| Scheduled task / 定时任务 | General worker loop / 一般执行循环 | Durable schedule, occurrence identity, unique claim / 持久安排、执行编号、唯一领取 | Existing orchestration unit / 原编排章节 | Inspected implementation / 实现观察 | Concurrent claim and restart / 并发领取与重启 |

Distinguish a name mention, mechanism explanation, implementation example, runnable exercise and failure verification. Keyword matches alone do not establish coverage. Add a focused section to the appropriate unit when its prerequisites already exist; create a new unit only when it has a distinct capability and sufficient depth.

“提到术语”“讲清机制”“给出代码”“可以运行”“验证失败情况”是不同深度。对照时逐项看内容，不按关键词命中就算完成。优先补到已有章节，避免每个按钮都新建一章。

For each addition, connect a concrete problem to the mechanism, implementation choices, failure windows and behavioral checks. Include storage shape or a code/table example where it resolves an implementation question. Reuse the established running example so a platform update does not accidentally change the book's business domain.

每个补充都回答：解决什么问题、数据放哪里、过程怎么走、哪里可能失败、怎样证明做对。沿用原书业务例子，把新功能接进完整任务，不拼成功能清单。

## Separate evidence and teaching design / 区分观察与讲解设计

A screenshot can establish an exposed interface, not its server implementation. Bundled client code can establish client behavior, not backend guarantees. A dependency name or class name alone is only a lead; trace the relevant execution path. Record observed version, date, baseline and source location. If no previous version is known, describe a snapshot difference rather than claiming an exact release addition.

截图能说明有入口；客户端代码能说明本机行为。两者都不能单独证明服务端正确执行。明确“观察到的对应点”和“本节给出的通用设计”，不要把教学 SQL 或示例协议写成产品原始实现。

Use a user-approved platform alias consistently. Keep real identifiers, credentials, internal URLs, raw application source and private screenshots out of a public skill repository. Preserve private provenance separately when needed. Public examples must be independently authored and generic.

平台可按用户要求化名。公开的是通用机制与原创示例，私有实现证据单独保存。身份、项目、环境和资料权限贯穿检索、图谱、缓存及工具执行。

## Keep related mechanisms distinct / 理清相近概念

- Code graph: symbols, imports and calls. Business graph: entities, rules and source-backed relations. Neither proves the live request path; verify deployment and trace evidence separately.
- Compaction: limits active context while retaining source history. Recovery: decides where a task can safely continue. Memory retrieval: selects facts. Prefix caching: reuses provider computation under a distinct policy.
- Scheduled task: stores an arrangement and its occurrences. Lease: limits execution ownership. Fencing: rejects stale writers. Idempotency and reconciliation still handle remote effects.
- Computer use: observe, locate, authorize, act and verify. Distinguish DOM/semantic targets from screenshot coordinates; cover stale observations, user takeover, system permissions and unknown write outcomes.
- Source restore, process restore, code rollback and database migration have different recovery contracts.

代码关系、业务关系和真实运行路径分开；压缩、记忆和缓存分开；领取任务、保持执行权和防止旧写入分开。每个机制都要解释自己的边界及怎样配合其他机制。

## Preserve the source pipeline / 保持可重建

Edit authoring sources and regenerate artifacts through the project's build path. Preserve IDs, answers, exercise contracts and saved progress unless migration is explicitly scoped. Repeated generation should be stable. If an old text-rewrite layer cannot recognize already-edited content, use an explicit reviewed mapping; do not infer correct answers from array positions.

内容生成前后核对编号、答案、代码、链接和进度兼容性。新增平台说明也要能重复生成。发现构建旧问题时记录修复原因，不能直接改生成 JSON 绕过。

Report coverage added, checks performed and remaining implementation gaps. Keep technical correctness and browser visibility separate. Reader outcome claims still require human evidence; a complete topic checklist does not prove someone can independently build the system.
