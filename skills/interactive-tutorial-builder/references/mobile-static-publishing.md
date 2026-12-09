# Mobile Static Publishing & End-to-End Verification / 静态电子书、移动端适配与发布验收

Use this reference when turning an interactive tutorial or companion system handbook into a fast, phone-friendly static web app (hosted on GitHub Pages and/or a static hosting platform) while keeping optional desktop local runners intact.

当交互式教程或配套实战手册需要部署为手机随时可读、极速打开的纯前端静态应用（GitHub Pages 与/或独立静态托管），同时兼容电脑端本地代码运行器时，按本指南设计与验收。

## 1. Static Book Architecture / 纯前端静态书分层架构

Separate reading surfaces, structured data, and optional local execution cleanly so the site works standalone from any static host or subpath:

- **Core reader (`index.html` + SPA module)**: primary curriculum, dual navigation views (progression & capability), knowledge search, progress indicator, and reading/practice panes.
- **Companion pages (`maps.html`, `library.html`, `model-guide/`, `references/`, `*-guide.html`)**: focused entry points for system maps, deep libraries, Q&A radars, or companion-tool handbooks (such as a pure-static architecture guide for a local desktop/server app).
- **Structured data (`data/`)**: generated index + lazy-loaded chapter chunks rather than one monolithic startup bundle.
- **Optional desktop runner (`runner/` or local backend)**: runs only on `127.0.0.1` / `localhost` for real code compilation, sandboxing, or database verification. Never assume it exists in browser static hosting.

把「阅读界面、数据分片、可选本地执行器」彻底解耦：纯静态托管即可完整阅读、检索、看图与记录阅读进度；回到电脑端启动本地服务后，再解锁编译运行与后端凭证验收。配套本地桌面/服务端工程（如交易工作台或 Agent 桌面原型）不强行静态化，而是提炼为一份站内**纯静态实战架构指南页**，用零截图内联 SVG 线框图讲透界面与链路。

## 2. Mobile Reading Standards / 手机端阅读适配标准

Design for narrow phones (`390×844` and `375×667`) as first-class reading devices, not shrunken desktop pages:

- **Zero horizontal overflow (`scrollWidth <= innerWidth`)**: apply `grid-template-columns: minmax(0, 1fr)` on single-column mobile grids; isolate wide tables, code blocks, and SVG diagrams inside `overflow-x: auto` containers with readable native font sizes.
- **Unified bottom tab bar (`.mobile-tabbar`)**: on `@media (max-width: 900px)`, share one fixed 3–5 tab bottom navigation bar across all top-level HTML pages so learners switch between Main Book, Companion Guide, Library, and Radar with one thumb tap.
  - Respect safe area insets: `padding-bottom: calc(6px + env(safe-area-inset-bottom, 0px))`.
  - Reserve bottom clearance on `body` (`padding-bottom: calc(68px + env(safe-area-inset-bottom, 0px))`) and lift toast notifications above the bar so nothing is obscured.
  - Support light and dark themes consistently and mark the active tab with `aria-current="page"`.
- **Drawer + sticky section navigation**: collapse long sidebars into a toggleable mobile drawer with backdrop close and Escape key support; add Prev/Next bottom pagers and sticky horizontal section pills on multi-chapter guides.

手机端以 `390px` 和 `375px` 为硬基准：严禁整页横向溢出；大表格、代码块与 SVG 图只在局部容器横向滚动；所有顶层页面接入统一的移动端底部 Tab 栏与安全区留白；目录抽屉支持遮罩关闭与键盘回退，长文库页配底部上一篇/下一篇翻页。

## 3. Asset & Payload Slimming / 资源瘦身三板斧

Target **< 500 KB transferred on initial home load** over mobile cellular networks:

1. **Split monolithic curriculum JSON**:
   - Keep a lean `data/book-index.json` (navigation trees, titles, glossary terms, question summaries, and module stats).
   - Emit per-chapter chunks under `data/chapters/<chapter-id>.json` and fetch on demand in `openUnit()` with in-memory `Promise` caching.
   - Move optional cross-reference maps (e.g., Q&A radar jump mappings) into lazy JSON files loaded only when opening review dialogs or `?question=` deep links.
   - Remove `cache: 'no-store'` from static JSON fetches and use versioned query strings (`?v=<release>`) so browser and CDN caches work.
2. **Lazy-load heavy diagram & runtime engines**:
   - Never put multi-megabyte engines (e.g., Mermaid ~3 MB, Dagre, Pyodide) as blocking `<script>` tags on `index.html`.
   - Load graph layout libraries only when a chapter contains diagrams, and load sequence/Python engines only when a sequence diagram renders or the learner clicks Run.
3. **Optimize visuals & prefer inline SVG wireframes**:
   - Resize avatars and decorative thumbnails to `160×160` WebP (`quality 80–85`, typically 5–10 KB each) with `loading="lazy" decoding="async"`.
   - For companion UI/architecture guides, author **inline SVG wireframes/diagrams** matched to the book's palette instead of heavy raw screenshots—crisp at every DPI, theme-friendly, and negligible in bytes.

首屏网络传输控制在 500 KB 以内：单体大 JSON 拆成轻量索引 + 按章懒加载分片并取消 `no-store`；Mermaid / Dagre / Pyodide 全部改动态按需加载；头像压成 `160×160` WebP 并懒加载；配套系统指南优先用内联 SVG 线框图替代大体积截图。

## 4. Honest Static-Mode Fallback / 静态模式探测与诚实打卡降级

Static hosts have no `/api/run` or `/api/check` backend. Never leave buttons deadlocking with `501` errors or wiping saved progress on reload:

- **Zero-noise runner detection**:
  - When `location.hostname` is not `localhost` / `127.0.0.1`, immediately set `runnerAvailable = false` without firing doomed `/api/*` probes that pollute console logs.
  - On `localhost` / `127.0.0.1`, probe a lightweight `GET /api/health` endpoint once to distinguish the real local runner from a plain static file server.
- **Graceful exercise & completion UX**:
  - Clicking Run / Test in static mode displays a clear informational card explaining that sandbox execution requires the desktop local runner command, and offers a **one-click copy code** action plus reference-solution disclosure.
  - Clicking Mark Complete in static mode records local reading progress in `localStorage` (`staticCompleted: true`) and updates the progress ring immediately.
  - On page reload, `revalidateCompletedEvidence()` must **preserve** locally completed units when `runnerAvailable === false` instead of deleting them after failed `/api/check` calls.
- **Evidence honesty contract (critical)**:
  - Distinguish local reading progress (`staticCompleted`) from trusted server-verified execution proofs (`runProof`, `completionProof`). Label static completion honestly in UI copy and data fields; never claim that a static-mode checkmark proves learner Go/Python/SQL code compiled and passed tests.

在非本地域名直接静默进入静态阅读模式（零无效 API 报错）；运行按钮降级为「静态模式说明 + 一键复制代码 + 参考答案」；标记完成写入本机 `localStorage` 且刷新后不被重校验清空。**红线**：代码和文案必须明确区分「本机静态阅读打卡」与「本地沙箱运行验收凭证」，绝不把静态勾选伪装成代码已通过测试的证明。

## 5. Dead-Link & Subpath Hygiene / 死链与子路径兼容规范

GitHub Pages project sites serve under `/<repo-name>/`, whereas custom domains and app hosting serve under `/`. Every internal link must work identically under both:

- **Forbid root-relative links**: never write `href="/"`, `href="/#chapter-1"`, or `href="/?question=Q001"` in subpages (`references/`, `model-guide/`). Always use relative paths (`../index.html`, `../index.html#chapter-1`, `../index.html?question=Q001`).
- **Automated static link audit**: before publishing, run a script verifying:
  - 100% of navigation `unitIds`, `entryId`, and Q&A radar anchors resolve to real units and section anchors;
  - 100% of `projectLab.path` and HTML `href`/`src` local targets exist on disk;
  - zero broken images (`img.complete && img.naturalWidth === 0`).

严禁在子页面写死根路径 `/`，统一用相对路径 `../index.html`，确保同时兼容 GitHub Pages 子路径 `/<repo>/` 与独立根域名。发版前用脚本 100% 扫描目录 ID、锚点、Lab 路径与 HTML 资产引用，做到零死链。

## 6. Dual-Track Publishing Workflow / GitHub Pages + 静态托管双轨发布流程

1. **Keep `main` as source of truth**: commit source edits, chunk-generation scripts, and mobile styles cleanly on `main`.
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

Audit every top-level page and representative unit across desktop (`1440×900`) and narrow mobile (`390×844`, `375×667`) viewports using Playwright, triaging findings into three tiers:

| Priority | Failure Class | Release Gate |
|---|---|---|
| **P0 (Blocker)** | Page 404/500, uncaught JS error, broken static completion / reload progress wipe, 501 console failures on primary buttons, >2 MB blocking initial payload on mobile, stale production deployment | **Must be 0 before shipping** |
| **P1 (UX / Integrity)** | Horizontal overflow (`scrollWidth > innerWidth`) on 390px or 375px, subpath-breaking root `/` links, missing/misaligned mobile bottom tabbar, broken images or unrendered lazy SVGs, unreadable diagrams | **Must be 0 across all core routes** |
| **P2 (Polish)** | Minor metadata version drift, unindexed optional extra labs, third-party video iframe mobile fallback links, additional inline SVG architecture walkthroughs | **Track and batch in follow-up iterations** |

A release passes only when automated static scans report **0 broken links/assets**, and live Playwright checks report **0 page errors, 0 failed requests, 0 horizontal overflow, verified reload persistence of static completion, and verified cross-page relative navigation**.
