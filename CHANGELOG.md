# Changelog / 更新记录

## v0.3.0 — 2026-12-09

- 新增移动端静态发布与分级验收参考（`references/mobile-static-publishing.md`）：沉淀纯前端静态书分层架构、手机端 `390px`/`375px` 适配与统一底栏规范、首屏资源瘦身（数据分片、Mermaid/Dagre 按需懒加载、WebP 与内联 SVG 线框图）、静态模式诚实打卡降级（严格区分本地阅读进度与沙箱运行凭证）、相对路径死链审计、`gh-pages` + 静态云托管双轨发布流程，以及 P0–P2 Playwright 验收门槛。Added mobile static publishing and P0–P2 verification guidance (`references/mobile-static-publishing.md`).
- 在 README 中补充 `us-stocks-tradingagents-book` 作为静态电子书与内联 SVG 实战手册参考实现。Documented `us-stocks-tradingagents-book` as a companion static-book & SVG handbook reference in `README.md`.

## v0.2.0 — 2026-12-08

- 新增阅读设计参考：连续文章、导航与知识搜索、可访问图解、代码体验及克制配色。Added reader-design guidance for continuous prose, navigation/search, accessible diagrams, code interaction and emphasis.
- 新增内容更新参考：机制覆盖、平台对应点、证据边界及可重建内容。Added content-refresh guidance for mechanism depth, platform mappings, evidence scope and reproducible authoring.
- 新增双语 README、展示元数据及介绍。Added bilingual README, display metadata and introduction.
- 证据格式、校验器和运行依赖不变。Evidence format, verifier and runtime dependencies remain unchanged.

## v0.1.0

- 首个公开预览：课程合同、执行证据、四层验收及依赖轻量的证据校验器。Initial public preview with lesson contracts, execution evidence, four-layer acceptance and a lightweight evidence verifier.
