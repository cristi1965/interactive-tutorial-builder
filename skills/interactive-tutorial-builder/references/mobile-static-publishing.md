# Mobile Static Publishing & End-to-End Verification / 静态电子书、移动端适配与发布验收

Use this reference when turning an interactive tutorial or companion system handbook into a fast, phone-friendly static web app (hosted on GitHub Pages and/or a static hosting platform) while keeping optional desktop local runners intact.

当交互式教程或配套实战手册需要部署为手机随时可读、极速打开的纯前端静态应用（GitHub Pages 与/或独立静态托管），同时兼容电脑端本地代码运行器时，按本指南设计与验收。

## 1. Static Book Architecture / 纯前端静态书分层架构

Separate reading surfaces, structured data, and optional local execution cleanly so the site works standalone from any static host or subpath:

- **Core reader (`index.html` + SPA module)**: primary curriculum with a canonical order, optional capability grouping, knowledge search, labeled progress and task-appropriate reading/practice surfaces.
- **Companion pages (`maps.html`, `library.html`, `model-guide/`, `references/`, `*-guide.html`)**: focused entry points for system maps, deep libraries, Q&A radars, or companion-tool handbooks (such as a pure-static architecture guide for a local desktop/server app).
- **Structured data (`data/`)**: generated index + lazy-loaded chapter chunks rather than one monolithic startup bundle.
- **Optional desktop runner (`runner/` or local backend)**: runs only on `127.0.0.1` / `localhost` for real code compilation, sandboxing, or database verification. Never assume it exists in browser static hosting.

把「阅读界面、数据分片、可选本地执行器」彻底解耦：纯静态托管即可阅读、检索、看图、记录阅读进度及完成适用的静态自测。启动可用运行器后才能进行对应的真实运行与可信凭证验收。配套本地桌面/服务端工程（如交易工作台或 Agent 桌面原型）不强行静态化，而是提炼为一份站内**纯静态实战架构指南页**，用零截图内联 SVG 线框图讲透界面与链路。

## 2. Mobile Reading Standards / 手机端阅读适配标准

Design for narrow phones (390×844 and 375×667) and reflow at zoom, including 320 CSS px when applicable. Use the shared [reader design](reader-design.md) for hierarchy, navigation, search/Back, resume and focus.

- **No page-level horizontal overflow**: use shrinkable layout tracks such as `minmax(0, 1fr)`, let prose wrap and isolate wide tables, code blocks and diagrams in locally scrollable regions with readable text and keyboard access where required. Reach the last actionable content at narrow widths and zoom.
- **One persistent entry per action per breakpoint**: a single reader can use a compact top bar for directory/search. Add a bottom bar only for genuine peer destinations (e.g. main book and companion library) or a demonstrated one-handed access need. Choose the breakpoint to fit the layout. Keep the same destination entry across companion pages when useful; do not repeat directory, search or progress in two persistent bars.
- **Fixed controls when needed**: reserve space for their measured height plus safe area (e.g. `env(safe-area-inset-bottom, 0px)`) only while present. Check toasts, final controls and visible keyboard focus are not obscured. Mark active destinations with appropriate semantics, such as `aria-current="page"`; support existing themes.
- **Directory and section navigation**: collapse large sidebars into a disclosure or an accessible modal drawer. Use native `<dialog>` where suitable, with sensible initial focus, inert background, contained tab order, Escape and visible Close; retain backdrop dismissal for drawers where appropriate. Ordinary dismissal returns focus to the trigger; a chosen search result moves it to the destination. Add previous/next or local section anchors when useful, retaining canonical course order unless an explicit alternate path is active.
- **Local status and accessibility**: state messages and search counts use a local live region when needed; ordinary feedback keeps focus. Hidden controls stay out of the keyboard order. Verify behavior with actual keyboard actions and visual reflow rather than checking just the presence of a drawer or bar.

手机端检查 390px、375px 和适用的放大/重排宽度。禁止整页横向溢出，大表格、代码和图解按需局部滚动。单一阅读器优先紧凑顶栏，仅有同级目的地或明确单手需求才用底栏；同一断点每个动作只有一个常驻入口。固定栏按实际高度及安全区留白，抽屉可键盘打开和关闭，选中结果后聚焦命中小节，最后一项操作与焦点不得被遮挡。

## 3. Asset & Payload Slimming / 资源瘦身三板斧

Target **< 500 KB transferred on initial home load** over mobile cellular networks:

1. **Split monolithic curriculum JSON**:
   - Keep a lean `data/book-index.json` (navigation trees, titles, glossary terms and aliases, learner-visible exercise prompts, searchable section references and module stats).
   - Emit per-chapter chunks under `data/chapters/<chapter-id>.json` and fetch on demand in `openUnit()` with in-memory `Promise` caching.
   - Index learner-visible mechanism snippets and diagram labels either in the lean index or lazy searchable shards with stable section IDs. Exclude unrevealed answers, analyses, hidden tests and solution code from all learner-searchable resources.
   - Move optional cross-reference maps (e.g., Q&A radar jump mappings) into lazy JSON files loaded only when opening review dialogs or `?question=` deep links.
   - Remove `cache: 'no-store'` from static JSON fetches and use versioned query strings (`?v=<release>`) so browser and CDN caches work.
2. **Lazy-load heavy diagram & runtime engines**:
   - Never put multi-megabyte engines (e.g., Mermaid ~3 MB, Dagre, Pyodide) as blocking `<script>` tags on `index.html`.
   - Load graph layout libraries only when a chapter contains diagrams, and load sequence/Python engines only when a sequence diagram renders or the learner clicks Run.
3. **Optimize visuals & prefer inline SVG wireframes**:
   - Resize avatars and decorative thumbnails to `160×160` WebP (`quality 80–85`, typically 5–10 KB each) with `loading="lazy" decoding="async"`.
   - For companion UI/architecture guides, author **inline SVG wireframes/diagrams** matched to the book's palette instead of heavy raw screenshots—crisp at every DPI, theme-friendly, and negligible in bytes.

首屏网络传输控制在 500 KB 以内：单体大 JSON 拆成轻量索引 + 按章懒加载分片并取消 `no-store`；Mermaid / Dagre / Pyodide 全部改动态按需加载；头像压成 `160×160` WebP 并懒加载；配套系统指南优先用内联 SVG 线框图替代大体积截图。

## 4. Honest Static-Mode Fallback / 静态模式与可信进度

Read the [learning progress contract](learning-design.md) for evidence types, assistance, historical passes and current drafts. A static deployment can offer reading and disclosed static self-checks; execution is available only via a configured, validated adapter.

- **Quiet capability detection before interaction**:
  - For a known standalone static candidate with no configured runtime endpoint, declare real execution unavailable. Do not send requests to nonexistent `/api/run` or `/api/check` endpoints.
  - When a local runner is configured, distinguish it from a plain static file server via a bounded lightweight health check (e.g. `GET /api/health` on localhost). If a project explicitly supports a trusted remote/browser runtime, check and disclose that actual capability rather than inferring it from the page hostname.
  - Show checking, unavailable or available status beside runner-dependent tasks before the learner attempts Run. Handle later disconnection as an environment issue, retain work and offer recovery.
- **Usable alternatives**:
  - When execution is unavailable, replace or clearly disable the Run/Test action with an explanation plus a real alternative such as **Copy code**, the actual setup command or a link to configure the runner. Offer labeled static self-checks where appropriate and reveal solutions only through the explicit assistance flow.
  - Record reading through a clearly labeled **Mark read / 标记已读** action or disclosed reading criterion. Existing projects may retain compatible `staticCompleted` storage for reading records; label the indicator and denominator as reading.
  - Keep separate static self-check and trusted real-run results. A successful static check, a copied snippet, a solution reveal or starting the runner cannot create real-run evidence.
- **Persistence and evidence**:
  - Restore reading and drafts independently of the runner; unavailable or failed revalidation must not wipe local reading progress or saved work. If proof validation is unavailable, show the previous recorded result/history with its scope or validation status; do not upgrade a cached value into current trusted proof.
  - A previous pass can coexist with an unchecked/changed draft or later failure. Apply the same derived labels and counts in the exercise, course directory and progress panel. Only a valid result bound to the unit, submitted content and verifier can certify that execution.

静态页在操作前说明真实运行不可用或受限，并提供复制代码、实际配置方法或适用的静态自测。保留已读、草稿和历史结果；分别展示已读、静态自测通过、真实运行验证通过及本次状态。运行环境故障不算答错，历史结果不能替本次草稿背书。没有有效运行凭证时，禁用真实运行通过声明。

## 5. Dead-Link & Subpath Hygiene / 死链与子路径兼容规范

GitHub Pages project sites serve under `/<repo-name>/`, whereas custom domains and app hosting serve under `/`. Every internal link must work identically under both:

- **Forbid root-relative links**: never write `href="/"`, `href="/#chapter-1"`, or `href="/?question=Q001"` in subpages (`references/`, `model-guide/`). Always use relative paths (`../index.html`, `../index.html#chapter-1`, `../index.html?question=Q001`).
- **Automated static link audit**: before publishing, run a script verifying:
  - 100% of navigation `unitIds`, `entryId`, and Q&A radar anchors resolve to real units and section anchors;
  - 100% of `projectLab.path` and HTML `href`/`src` local targets exist on disk;
  - zero broken images (`img.complete && img.naturalWidth === 0`).

严禁在子页面写死根路径 `/`，统一用相对路径 `../index.html`，确保同时兼容 GitHub Pages 子路径 `/<repo>/` 与独立根域名。发版前用脚本 100% 扫描目录 ID、锚点、Lab 路径与 HTML 资产引用，做到零死链。

## 6. Dual-Track Publishing Workflow / GitHub Pages + 静态托管双轨发布流程

Follow this workflow when publication is authorized. Respect the project source branch and user-specified Git constraints.

1. **Keep the source branch as the source of truth**: include source edits, chunk-generation scripts and mobile styles in the candidate used for the release.
2. **Verify GitHub Pages build source before assuming auto-deploy**:
   - Inspect repo Pages config (`build_type`: `legacy` vs `workflow`).
   - If `build_type` is `legacy` (`gh-pages` branch), sync the built `interactive/` directory into `gh-pages` with a `.nojekyll` file via a clean temporary worktree, then push both `main` and `gh-pages` so production never lags on an old commit.
   - If using GitHub Actions (`pages.yml`), verify the workflow run succeeds and Pages source is set to `GitHub Actions`.
3. **Optional standalone static hosting (e.g., Grok Build / Cloudflare Pages / Vercel)**:
   - Package only runtime static assets (exclude local test scripts such as `*.cjs`, `node_modules`, and dev logs).
   - Verify no secrets or local machine paths exist in published files.
4. **Post-deploy live verification**: always curl and Playwright-check the **live public URL** (HTTP 200, updated `last-modified` timestamp, new version query string, and subpages) after publishing.

发布前先确认 GitHub Pages 是 `legacy (gh-pages 分支)` 还是 `GitHub Actions`，避免只推 `main` 导致线上停在旧版；推送静态产物时务必带 `.nojekyll` 并剔除本地测试脚本；上线后必须直接实测生产 URL 确认版本和 `last-modified` 已生效。

## 7. P0–P2 Prioritized Verification Gate / P0–P2 分级验收标准

Audit every top-level page and representative unit across desktop (1440×900) and narrow mobile (390×844, 375×667) viewports using Playwright. Include applicable narrow/zoom reflow, keyboard operation and the [learner-path acceptance scenarios](acceptance-and-evidence.md). For long courses, also traverse all generated reader routes at narrow width to check page errors and overflow. Triage findings into three tiers:

| Priority | Failure Class | Release Gate |
|---|---|---|
| **P0 (Blocker)** | Page 404/500, uncaught JS error, keyboard trap, inaccessible core action, false/forged completion, broken learning/lookup/Back/retry/resume path, reload wiping reading or drafts, failed required runner/fallback action, >2 MB blocking initial payload on mobile, stale production deployment | **Must be 0 before shipping** |
| **P1 (UX / Integrity)** | Page-level horizontal overflow (scrollWidth > innerWidth), duplicate persistent entries, fixed controls obscuring content/focus, subpath-breaking root links, broken images or unrendered lazy SVGs, unreadable diagrams (promote to P0 when a core path becomes unusable) | **Must be 0 across all core routes** |
| **P2 (Polish)** | Minor metadata version drift, unindexed optional extra labs, third-party video iframe mobile fallback links, additional inline SVG architecture walkthroughs | **Track and batch in follow-up iterations** |

For an edition declared static-only with no real execution, use the [static-scope acceptance contract](acceptance-and-evidence.md) and report content, browser and applicable pedagogy results with real runtime not applicable in the release summary. If real execution is promised, report it as unverified or failed until its runtime checks pass. The mobile gate alone cannot establish a runtime or full four-layer pass.

A release passes only when scoped static scans report **0 broken links/assets**, and actual browser checks report **0 page errors, 0 unexpected failed requests, 0 page-level horizontal overflow**, verified cross-page navigation and persistence, before-click runtime disclosure, truthful progress and successful core learner paths with keyboard and mobile controls. Record intentionally induced runner/network failures and their expected recovery separately. Verify the live URL after authorized deployment; unexecuted scenarios remain unverified.
