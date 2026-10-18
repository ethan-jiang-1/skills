# 工程 skill 的思路能迁移到办公信息加工吗？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [系统总览](../../_digest/system/README.md)

## 直接回答

能，而且真正值得迁移的是这套系统的**信息加工骨架**：先把目标与判断对齐，再把事实、决定和中间状态放进可协作的 artifact，用明确的质量门驱动迭代，最后把交接留给下一个人或 session。

不要把“工程 skill”逐句照搬到办公场景。代码的编译、测试、diff、commit 和 code review 有明确的机器判定；PPT、PDF、报告的正确性则同时取决于受众、要推动的决定、证据、叙事、呈现和组织约束。可迁移的是**协议和边界**，不是代码专用的执行步骤。

你说的 `spec` 在这里非常重要，但应改造成 **artifact brief**：它是请求者、内容/事实负责人、交付物作者、审阅者和 agent 之间的协作契约，而不只是“写代码前的文档”。

## 迁移时保留什么，替换什么

| 工程中的概念 | 办公信息加工中的对应物 | 作用 |
| --- | --- | --- |
| grilling | 目标、受众、决定与约束的澄清 | 防止 agent 把“做一份 PPT”误当成完整需求。 |
| domain model / `GLOSSARY.md` | 术语表、背景、口径和决策记录 | 让多人和 agent 对指标、对象、缩写说同一种语言。 |
| spec | artifact brief | 固定这次交付要帮助谁在什么情境下做什么决定。 |
| tickets / blocking edges | 工作包与前置依赖 | 区分事实待核、负责人待确认、材料待拿到与真正可开始的写作。 |
| prototype | 大纲、storyboard、示例页或低保真草稿 | 在昂贵排版之前暴露叙事和理解问题。 |
| TDD / code review | 证据、受众、结构、呈现四类质量门 | 给“好不好”建立可重复的反馈，而不是无限轮“再改改”。 |
| handoff | 决策就绪的交接 brief | 把上下文带到别处（换 harness、换目录、交给同事或中途分叉）时只携带必要状态；同 harness 同目录只是太长时用 `/compact`。 |

这里的核心变化是：**把 PPT/PDF 当成交付格式，不把它们当作全部事实源。** 意图应由 brief 承担，事实由证据包承担，叙事由大纲或 storyboard 承担，最终文件承担当下的呈现。这样一条反馈能落到正确层级，而不会变成对同一份幻灯片的无穷改字。

## 办公团队现在就能用什么

先从这四个开始，不要一上来复制整套工程 flow：

| 现有 skill | 办公场景中的直接用法 |
| --- | --- |
| `/grill-me` 与 `/grilling` | 在动笔前澄清决策、受众、成功标准、已知事实和未知事实。 |
| `/research` | 建一个带来源、结论和逐条 citation 的证据包（未决问题是可选的追加项，源码只要求每条主张可溯源），而不是让 agent 直接从模糊材料拼一份报告。 |
| `/handoff` | 将当前结论、待定事项和下一步压缩给新的 agent session；需要人际协作时，再把结论落进共享 brief 或 review record。 |
| `/writing-for-agents` | 当某类交付物反复出现时，用它设计一条真正适合该组织的办公 skill，而不是长期依赖通用提示词。 |

`/grill-with-docs` 与 `/domain-modeling` 也很有价值，但应把 workspace 明确设为某个业务主题或项目，维护的内容是术语、口径、背景和决策，而不是假装有 codebase。

## 最小可行的试点

选一个**每周或每月重复、需要至少两个人协作、又会被反复改的交付物**，例如经营周报、客户方案或管理层汇报。先只建立五个 artifact：

1. `brief.md`：目标决定、受众、范围、约束和验收标准。
2. `evidence.md`：每个关键主张的来源、可信度和待确认点。
3. `outline.md`：信息顺序、每页或每节只承担一个消息。
4. `review.md`：谁在什么质量门做出“通过、改什么、为什么”的决定。
5. 最终的 PPT、PDF 或其他交付文件。

每次反馈先问：它改变的是 **目标**、**事实**、**叙事** 还是 **呈现**？分别更新 brief、evidence、outline 或交付文件。这个分类比“第几版 PPT”更能控制反复迭代。

## 什么时候不值得流程化

不要给每封邮件、一次性通知或十分钟能定下来的小任务加完整的 brief、证据包和审查门。只有当工作至少具备反复出现、多人交接、关键事实需要核验、目标容易分歧或返工代价高等特征时，才值得把它变成一条 flow。流程的目的不是增加文档，而是消灭那些已经反复发生的误解和返工。

> 本文的文件名为最小示例；完整示例里的 canonical 名（`brief.md`、`evidence-register.md`、`storyboard.md`、`review-log.md`）见[季度经营复盘](./concrete-example-quarterly-operating-review.md)。

## 不要原样搬运的 skill

`/implement`、`/tdd`、`/code-review` 的现有正文直接绑定代码、测试、Git 或 PR（`/resolving-merge-conflicts` 曾列于此，已在 2026-09 v1.3.0 从插件移除）。它们提供的反馈循环和双轴审查思想可以迁移，但办公场景应做出新的 `produce-artifact`、`review-artifact` 或 `intake-triage`，并把完成条件换成业务可验证的标准。

完整映射见 [哪些 skill 可直接用，哪些应改造？](./skill-mapping.md)；面向 PPT/PDF/报告的实际流程见 [办公信息加工的 artifact 流](./office-information-flow.md)。想看一轮季度经营复盘究竟会产出哪些文件、各自写什么、怎样放进目录，读 [完整示例：季度经营复盘](./concrete-example-quarterly-operating-review.md)。
