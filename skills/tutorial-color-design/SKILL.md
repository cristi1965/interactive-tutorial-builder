---
name: tutorial-color-design
description: Design, audit or apply accessible color palettes for technical tutorials, documentation and coding labs. Use for HTML or CSS color extraction, semantic themes, code contrast and learning feedback. 分析教程配色、设计阅读主题、检查正文与交互状态的对比度，支持墨绿浅色主题。
---

# 教程色彩设计 / Tutorial Color Design

## 确定范围

先判断用户要分析、出方案还是落地。只做评审时交付色板、问题位置、改进示例与验证结果。实施时先查课程的样式源文件、主题切换和组件状态，沿用已有技术栈。保留用户指定的品牌色和现有深色主题。

## 从实际页面提取色彩

1. 读取 CSS 变量、组件样式和主题覆盖。按正文、标题、辅助文字、链接、选中项、主操作、代码、反馈和焦点记录前景与背景。区分源文件声明和浏览器实际计算值，注明透明叠加、渐变与图片背景。
2. 先处理影响阅读或判断的颜色。正文与辅助小字优先保证清晰，留一个突出主操作。栏目标题、选中状态、错误和成功同时使用文字、字重、图形或下划线表达。
3. 按用户需求保留品牌、调整局部色值或设计新主题。明确哪些颜色可复用，哪些需要加深。先在一节有长文、代码和失败反馈的课中验证，再推广到同类页面。

## 可选墨绿浅色主题

读取 [主题样式](assets/teal.css)。只有用户选择墨绿风格或新课程采用此方案时，才在阅读区根节点设置 `data-tutorial-theme="teal"`。在现有样式入口引入 CSS，优先把变量映射到已有组件。其他主题应能独立切换。正文用 `.reader-prose`，导航用 `.reader-nav` 配合 `aria-current="location"`，主操作用 `.reader-primary`，代码容器用 `.reader-code`。反馈区域用 `data-feedback="pass"`、`"error"` 或 `"warning"`，同时显示状态文字。

白底留给文章，深青灰正文用 16 px 和 1.82 行高，正文约 36–44 个汉字一行。图表和代码可用更宽空间。深青底代码区保留语法高亮，编辑器和高亮层保持一致。正文链接常驻下划线，目录小字用较深的灰绿。选中项用浅绿底和加粗文字。分隔线仅用于辅助分组，必要控件边界使用更深的颜色。

## 验证和交付

- 按 [WCAG 文字对比度](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) 检查普通文字至少 4.5:1，大字至少 3:1。按 [非文字对比度](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) 检查必要的控件边界、图形及焦点提示与邻色至少 3:1。按 [颜色使用](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) 检查灰度下能否辨认状态。
- 对不透明 sRGB 色值，将每个通道归一化到 0–1。通道值不大于 0.04045 时除以 12.92，否则计算 ((值 + 0.055) / 1.055)^2.4。线性通道按 0.2126、0.7152、0.0722 加权求和得到亮度 L。对比度为 (较大 L + 0.05) / (较小 L + 0.05)，先判定再四舍五入。透明色先与实际底色合成。
- 用桌面与窄屏检查普通、悬停、选中、键盘焦点、错误和重试。核对长标识符、代码复制、草稿和答案显示。保留原文、链接地址、可运行代码、测试输出和完成条件。静态演示与实际运行结果要有明确标识。
- 交付时列出色值、用途、前景与背景的实测比值、调整前后示例和未验证项。区分静态色值检查、浏览器实测和读者反馈。
