# Reader Design / 阅读与交互设计

Use this reference for reader architecture, fast knowledge lookup, visual emphasis, diagrams, editors and accessible navigation. The target project implements these behaviors.

## Orient and preserve continuous reading / 阅读定位与连续文章

The first screen answers three questions: where am I (unit and current context), what will I be able to do (observable capability), and what is the next useful action? A new reader can follow a recommended start; a returning reader can resume. Emphasize at most one primary action for the current state; an article that only needs reading may have none. Explain prerequisites and link to them, gating only an action that truly cannot proceed.

Start with continuous prose. A useful sequence is authentic scenario → mechanism and limits → example or flow when needed → practice → evidence sources. Vary the sections to fit the lesson. Use headings and local anchors; separate explanation, practice and reference panes only when they help a real task. Lookup may use a compact index and snippets while practice gives its editor and feedback more room.

章节首屏交代位置、学完能做的事和下一步。先修内容默认推荐并提供链接，确实不能继续的操作才阻断。长读优先连续文章，查阅允许紧凑索引，练习按需提供更大的工作区。栏目顺序与分栏由任务决定。

When replacing legacy cards, classify each block as unique explanation, executable interaction, reference or duplicate. Keep useful exercises, solution access, dialogue and sources. Remove duplicate narration at the source/render boundary and test the chosen visibility policy.

## Directory, search and resume / 目录、搜索与续读

### Distinct navigation roles / 导航职责

- Define a canonical course order from prerequisites, with a recommended starting unit. Keep directory grouping, current section and practice panes separate. Use stable unit and section IDs across views, URLs and progress.
- Grouping by capability/topic or filtering the directory changes only which entries appear and how they are organized. Previous/next remain in canonical order. If a genuinely useful alternate learning path exists, enter it explicitly, label the active path by name, use its order for previous/next and provide an exit that restores canonical order at the current unit where possible.
- Use a section outline for a long article, and a compact course entry for a short one. Avoid stacking course directory, local outline, tabs and shortcut navigation when they solve the same task. Large optional libraries can be separate groups; expand matching groups and keep the current selection visible.
- Cross-unit navigation updates URL, title, active directory item and destination focus. Running, checking, requesting a hint or a routine pane switch keeps the unit, scroll and relevant control stable. Intentional location navigation can reveal a pane and update the deep link.

按能力分组只是重排目录，正文上一篇/下一篇仍按课程顺序。只有读者主动进入具名能力路径才改变翻页，界面显示路径并允许退出。共用同一单元和进度，短课按需省去多余导航。

### Search that can return / 可返回的知识点搜索

Index unit and section titles, terminology and authored aliases, mechanism paragraphs, visible diagram node labels and exercise prompts. Exclude unrevealed answers, explanations of answers, hidden tests and solution code from the learner search index and snippets. Author visibility/index rules at the source so a static index does not accidentally disclose hidden material. Normalize case, full-width forms and aliases without changing stored content. Treat snippets as text.

Each result displays the unit, section and a short matching excerpt. Activating it loads the unit if needed, expands the matching group/pane, renders the target and updates the shareable unit/section deep link. Move focus to the matching section heading or meaningful target (make it programmatically focusable if needed) and scroll it into view. Handle lazy-loaded, folded or hidden targets before moving focus. Preserve the previous logical location, scroll and relevant view/filter/query in navigation history so browser Back restores that context. A casual search or filtering action alone does not create a new article location.

搜索精确术语、别名、机制段落、可见图解节点及题干；结果显示单元、小节与命中摘要。未揭示的答案、解析与隐藏测试不得进入索引。选中结果后加载、展开、深链接、滚动并聚焦目标小节；浏览器返回恢复原阅读上下文和必要的查阅状态。

### Resume priority / 恢复优先级

On entry resolve, in order:

1. A valid explicit deep link to a unit, with an optional section or pane target (including a migrated ID). A valid unit-only link still takes precedence over a different saved position.
2. A valid saved local reading position if the reader is entering without a usable deep link.
3. The course's recommended start.

A stale/missing link can fall back to an available parent location or the next valid priority with a brief explanation or a correction link. Bad, unavailable or denied local storage must leave navigation and reading usable. Restore logical anchors and relevant pane state before relying on pixel offsets; respect explicit browser history traversal and avoid writing a new resume position over its restored context until the learner moves. Persist drafts independently from position. Keep evidence separate from resume data.

有效的明确深链接优先于有效本机位置，再到推荐起点。坏链接、旧 ID 或存储不可用时可正常阅读；用稳定锚点复位，草稿单独保存，历史返回不被续读覆盖。

## Typography and emphasis / 正文排版与重点配色

Use comfortable prose width, clear heading intervals, short paragraphs and introduced terminology. Split independent conditions into bullets and keep causal explanations connected. Let wide code, tables and diagrams occupy more space than prose. Long identifiers may wrap in prose; keep justified wide content in locally scrollable regions, preserving copy output and code formatting.

Use explicit authored emphasis or a small reviewed vocabulary for fields, mechanisms and constraints. Limit emphasis to a few places per block. Headings, selected items, links, focus and feedback must retain readable non-color cues (underlines, text, weight, visible outlines or meaningful icons). Keep light and dark color roles distinct. Preserve text, links, code, answer values and copy output; enhancement must be idempotent and avoid marking editable or executable content.

### Optional teal theme / 可选墨绿主题

For an opted-in light reader, import the bundled [teal.css](../assets/teal.css) and set `data-tutorial-theme="teal"` on the reader root. Map tokens to existing components or use `.reader-prose`, `.reader-nav`, `.reader-primary` and `.reader-code`. Preserve existing brands and other themes; remove the attribute for those themes.

白底用于文章，墨绿强调主操作，浅绿加粗标明当前位置，深青代码区区分解释和代码。正文链接常驻下划线；目录小字用 `--reader-muted`。反馈属性 `data-feedback` 取 `pass`、`error` 或 `warning` 时还须显示证据类型及状态文字，例如“静态自测通过”或“真实运行验证通过”。

Check actual backgrounds for text, syntax, links, headings and focus, including hover, selected and error states. Map dark code-region descendants to readable light foregrounds and focus outlines where needed; inherited prose styles may require component overrides. Normal text needs 4.5:1 contrast (large text 3:1), and essential non-text indicators need 3:1 against adjacent colors. Theme switching preserves content, drafts, clipboard output and evidence.

## Diagrams and code / 图解与代码交互

Choose diagrams by the question: sequence for participants exchanging messages, flow for decisions, state for transitions, data for movement and relationship for structure. A graph edge is not necessarily an execution step. Use an editable source and a readable textual path.

When playback helps explain a mechanism, advance one edge or message at a time, explain the active step and pause at unresolved branches. Provide previous/next, pause and restart; bound retries and cycles. Pause on hidden tabs, offscreen diagrams and modal transitions. Honor reduced motion and offer keyboard operation plus a textual alternative. Preserve readable diagram labels with local scrolling or enlargement on narrow screens.

Use consistent syntax highlighting for article snippets, starter editors and revealed solutions. Keep editor and overlay font, line-height, padding and scroll aligned. Size short code by content with sensible limits. Preserve drafts, confirm destructive resets, and label actual output distinctly from example output or simulation. Follow the [learning design contract](learning-design.md) for feedback, assistance and evidence states.

## Responsive controls and focus / 响应式入口与焦点

- Keep one persistent entry per action at each breakpoint. A single reader can use a compact top bar. Use a bottom bar only for genuine peer destinations or demonstrated one-handed access needs. If both bars exist, their actions have distinct roles. Apply safe-area and fixed-control clearance only where needed. Check the last control, visible focus and local scrolling at narrow widths and zoom/reflow (including 320 CSS px when applicable).
- Prefer native `<dialog>` with modal semantics for a blocking search or navigation panel when supported. Give it an accessible name and visible close control, place initial focus on a sensible control/heading, keep background content inert, and keep Tab/Shift+Tab inside while open. Escape, explicit close and any supported backdrop dismissal restore focus to the trigger; if the trigger disappeared, restore to an equivalent logical control. If selecting a search result navigates away, close and focus the destination instead of returning to the trigger. Non-modal disclosures use normal document focus order and do not trap it.
- Use native controls with clear accessible names, logical heading and Tab order, visible focus and current/selected semantics such as `aria-current` for the active location. Hidden drawers and panes must be inaccessible to keyboard navigation. Keep keyboard access to locally scrolling wide regions when needed.
- Announce updated result counts, loading and exercise feedback via a small status region (for example `role="status"` or an appropriate live region); associate errors with inputs. Routine messages do not take focus and the full article is not a live region. Avoid sticky controls that cover the focused element.

手机顶部和底部不重复放目录、搜索、进度。模态搜索或目录打开时合理聚焦、背景不可操作、Tab 循环且能 Escape/可见按钮关闭；正常关闭回触发点，选中搜索结果则聚焦命中段落。状态播报限制在局部区域，普通反馈不抢焦点。放大后内容仍可达、代码等局部滚动、固定栏不遮挡焦点。

## Browser acceptance / 浏览器验收

Use the [acceptance scenarios](acceptance-and-evidence.md) on the served candidate. Capture representative before/after desktop and narrow-screen screenshots. Check visible states and keyboard behavior in default and revealed panels, both supported themes, long headings, expanded answers, copy/draft/reset/persistence paths and reflow. For long courses, traverse all generated reader routes at a narrow width with no page errors or page-level horizontal overflow. Update real interaction assertions when navigation changes; DOM presence and fixed pixel heights alone cannot establish readability or operability.
