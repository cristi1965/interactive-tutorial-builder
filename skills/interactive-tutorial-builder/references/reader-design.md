# Reader Design / 阅读与交互设计

Use this reference when a tutorial feels long, crowded or hard to navigate, or when adding search, code editors or interactive diagrams. These are implementation requirements for the target project, not a bundled reader engine.

## Continuous reading / 连续阅读

Start with ordinary article flow: a concrete problem, the mechanism, an example, failure cases and a way to check the result. Use headings and local anchors for movement. Introduce separate explanation, practice and reference panes only when their tasks benefit from separation; retain continuous prose inside the article pane. Match the user's preferred reading mode rather than enforcing a fixed sequence.

正文优先采用连续文章。场景、机制、例子、失败情况和验证方法自然衔接。小节目录负责跳转；是否拆分正文、练习和参考区，由读者任务决定。不要把每一段都变成必须点击“下一步”的页面。

When a new article replaces legacy cards, classify each old block as unique explanation, executable interaction, reference or duplicate. Keep the executable editor, solution access, dialogue and sources that remain useful. Remove duplicate narration at the source/render boundary, with explicit tests for the chosen visibility policy.

新正文上线前，逐块检查旧卡片。相同机制讲一遍即可；独立例子、代码编辑器、查看答案、有效对话与来源继续保留。来源可放到参考区，避免长列表打断正文。

## Navigation and search / 目录与知识点搜索

- Provide a recommended prerequisite order and a capability/topic view when both serve real needs. Both use the same unit IDs and progress; “next article” follows the selected view.
- Search titles, glossary, mechanism sections and questions. Return a short matching excerpt and the destination section, not only chapter names.
- Normalize case, full-width forms and authored aliases without changing stored content. Escape snippets as text and reveal the destination pane before moving focus.
- Group large extension libraries separately. Filtering expands matching groups and keeps current selection understandable.

按顺序阅读和按能力查找共用同一批内容，不复制两份章节。搜索“LangChain”这样的知识点，应显示命中段落，并能直接到达该小节。目录折叠、分页或隐藏面板不能让搜索结果无法访问。

## Typography and emphasis / 正文排版与重点配色

Use a comfortable reading width, clear heading intervals and short paragraphs. Split independent conditions into bullets; keep causal explanations in connected prose. Introduce a technical term before relying on it. Replace abstract slogans with inputs, actions, outputs and failure behavior.

一句话交代一件主要事情。条件、步骤和检查项适合分点；原因和推导保持完整。保留必要术语并解释用途，不用生硬口号代替机制。

Use explicit authored emphasis or a small reviewed vocabulary for fields, mechanisms and constraints. Keep color roles distinct across light and dark modes. Limit emphasis per short block; retain weight or another non-color cue. Check at least 4.5:1 contrast for normal-size emphasis on its actual background. Preserve text, links, code, answer values and copy output; enhancement must be idempotent and must not mark editable or executable content.

字段、关键机制和限制条件可以使用不同颜色，但每条只强调少数位置。颜色之外保留字重提示。不能把整段染色，也不能为高亮改掉代码、题目答案或复制内容。

### Optional teal theme / 可选墨绿主题

For an opted-in light reader, import the bundled [teal.css](../assets/teal.css) through the course stylesheet and set `data-tutorial-theme="teal"` on the reader root. Map tokens to existing components or use `.reader-prose`, `.reader-nav`, `.reader-primary` and `.reader-code`. Keep diagrams and editors outside the prose width constraint. Switch the attribute off for other themes.

保留课程已有配色。选用墨绿浅色主题时，白底用于长文，墨绿用于主操作，浅绿底加粗标明当前目录。正文链接保留下划线。目录小字用 `--reader-muted`，焦点环在深色代码区使用浅色。反馈属性 `data-feedback` 取 `pass`、`error` 或 `warning`，并提供可读的状态文字。只有真实验证通过后才标为通过。

Check the actual backgrounds for text, syntax highlighting and focus indicators, including hover, selected and error states. Normal text needs 4.5:1 and essential non-text indicators need 3:1 against adjacent colors. Verify that theme switching preserves text, drafts, clipboard output and proof state.

## Diagrams and motion / 图解与动画

Choose diagrams by the question: sequence for participants exchanging messages, flow for decisions, state for transitions, data for movement and relationship for structure. A graph edge is not necessarily an execution step. Use a rendering library and editable source, with a readable textual path.

时序图解释谁和谁交互，流程图解释分支，状态图解释状态变化，关系图解释结构。关系连线不能被动画误演成执行顺序。

For playback, advance one edge or message at a time, explain the active step, and pause at unresolved branches. Provide previous/next, pause and restart; bound retries and cycles. Pause on hidden tabs, offscreen diagrams and modal transitions. Honor reduced motion. On narrow screens preserve readable text using horizontal scrolling and enlargement rather than shrinking the full diagram into illegibility. Keep keyboard controls and an accessible textual alternative.

动画应帮助读者追踪机制。分支要能选择，循环要有边界。手机保留可读字号，可横向滚动或放大；关闭动态效果后仍能逐步查看。

## Code and practice / 代码与练习

Use consistent syntax highlighting for article snippets, starter editors and revealed solutions. Keep editor and overlay font, line-height, padding and scroll synchronized; size short code by its content with sensible limits. Preserve drafts and provide reset confirmation where data could be lost. Show actual test output separately from explanation and simulation.

正文代码和答案代码都要高亮。四行代码无需占满一整屏。输入层和高亮层必须对齐；运行测试、重置代码、查看答案的含义要明确。示意结果不能伪装成真实运行。

## Browser acceptance / 浏览器验收

Record representative desktop and narrow-screen screenshots before and after changes. Check light/dark themes, long headings, unbroken identifiers, expanded answers, mobile menu/Escape, focus return, clipboard text, drafts and persistence. Test both the default view and revealed panels; a hidden element remaining in the DOM is not visible-content coverage. For long courses, traverse all routes at a narrow width and assert no page errors or horizontal overflow.

以项目真实断言为准。目录跳转应保留章节 URL，展开正确区域并把焦点移到目标。改成真 Tab 后，相应更新可见性测试，不能只删除失败断言。页面高度只用于发现问题，不以固定像素数代替阅读质量。
