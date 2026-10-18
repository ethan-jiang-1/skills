# 信息工作手册（Manual）

这里不是一门需要顺读的课程。你已经能说出眼前的问题，或刚从一篇场景教程走出来、遇到了具体复杂度时，从下面直接查。

每页保留完整模板、两条贯穿案例、例外、质量门和可迁移方法。读到当前问题已经有一个可靠的下一步时就可以停，不需要把整页记住。

## 从当前卡点进入

| 你现在卡在哪里 | 打开这页 | 读完带走什么 |
| --- | --- | --- |
| 不确定这是不是信息工作，或不知道最早应该修正哪个 artifact | [从当前问题选择入口](./choose-an-entry.md) | 任务定位卡、任务入口卡和不过度流程化的下一步。 |
| 目标、使用者、范围、完成条件或工作包还不稳定 | [任务与交付物简报](./task-and-brief.md) | 任务加工单、artifact brief 和可领取工作包。 |
| 材料、数据、主体、日期或说法还不能当成事实 | [事实与证据](./facts-and-evidence.md) | 调研问题、证据台账、冲突处理和共同口径。 |
| 有材料却不能形成可信的推荐、比较或取舍 | [判断与取舍](./judgment-and-options.md) | 判断框架、主张链、方案比较和小验证。 |
| 要形成报告、PPT、brief 或决定，但还不能让读者审核和行动 | [可审核交付与读者审核](./delivery-and-review.md) | 交付结构、行动链和读者审核方法。 |
| 多人、人机或多 agent 要加工、审核、换手或重新汇合 | [协作、审核与交接](./collaboration-and-handoff.md) | 协作约定、审核记录、业务交接包和汇合规则。 |
| 同类工作反复返工，想稳定下一次但不想启动流程改造 | [让重复工作稳定](./reliable-repetition.md) | 可复用工作包、针对性质量门和微改进记录。 |

## Skill 的边界

这里只把少数与信息工作完成条件相容的 skill 作为直接入口：

- [**`/grill-me`**](../../skills/productivity/grill-me/SKILL.md)：人必须确认目标、取舍或授权时，帮助逐轮问清关键决定。
- [**`/research`**](../../skills/engineering/research/SKILL.md)：需要一手来源和引用时使用；研究笔记按仓库既有约定存放，没有约定时由 agent 自选并说明。
- [**`/to-questionnaire`**](../../skills/productivity/to-questionnaire/SKILL.md)：关键信息在别人脑子里——grill the send, not the subject；产出结构化问卷发给对应的人。
- [**`/handoff`**](../../skills/productivity/handoff/SKILL.md)：要把上下文带到别处（换 harness、换目录、交给同事或中途分叉）时压缩对话；同 harness 同目录只是太长时用 `/compact`，长期事实仍在业务 artifact 中。
- [**`/wait-what`**](../../skills/productivity/wait-what/SKILL.md)：agent 的消息没跟上——用简易英语和 GLOSSARY.md 术语重新表达刚才的内容（多份词表时跟 `GLOSSARY-MAP.md` 找到正确那份）。
- [**`/wizard`**](../../skills/engineering/wizard/SKILL.md)：配共享工作区、数据源或工具访问——只有人能做的配置步骤，生成交互式 bash 向导。
- [**`/teach`**](../../skills/productivity/teach/SKILL.md)：需要跨多个 session 学会一个会反复用到的业务领域时，在专属学习工作区中使用；见[教程 05](../tutorial/05_learn-a-domain-over-time.md)。
- [**`/grill-with-docs`**](../../skills/engineering/grill-with-docs/SKILL.md)：团队术语、对象边界或指标口径反复混淆时，在可安全写入的共享工作区中维护 `GLOSSARY.md`；见[教程 06](../tutorial/06_build-a-shared-language.md)。
- [**`/writing-for-agents`**](../../skills/productivity/writing-for-agents/SKILL.md)：一个重复场景已经稳定运行、团队准备设计专用 skill 时才使用；见[教程 07](../tutorial/07_turn-a-repeatable-workflow-into-a-skill.md)。

工程专用 skill 不在这里伪装成命令。它们的证据、责任、拆分或审核原则会在对应页中被明确地作为方法迁移，而不是让业务团队照搬 SDLC 流程。

## 和教程的关系

[场景教程](../tutorial/README.md) 让你先完成一件具体工作；手册只接住教程中已经显露的复杂度。两者之间没有毕业顺序，也不要求读者补齐全部章节。
