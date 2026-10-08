# 哪些 skill 适合智能体应用的需求工程（摸清意图、调研、澄清，并形成初步计划）？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [Skill Graph](../../_digest/patterns/skill-graph.md)

## 直接回答

需求工程就是这套 skill 体系主流程的**前半段**，用五个能力接力：`/grill-with-docs` 澄清意图，`/research`、`/to-questionnaire`、`/prototype` 三个探针补齐对话回答不了的部分，`/to-spec` 加 `/to-tickets` 把结论固化成初步计划。唯一的前置是一次 `/setup-matt-pocock-skills`。

两个换挡条件：想法大到装不进一个 agent session 时，把澄清入口换成 `/wayfinder`（决策地图）；需求不是你提的、而是外部涌进来的原始请求时，从 `/triage` 进。`/grilling` 和 `/domain-modeling` 是运行在这些 skill 下面的共享引擎，通常不必单独调用。

## 什么时候这样做

按你此刻卡在哪一步选：

1. **有个想法，能装进一个 session 聊完** → `/grill-with-docs`。它用逐轮 frontier 面试把想法问透，并随手把定下来的术语写进 `GLOSSARY.md`、把难逆转的决策写成 ADR。不在任何工作目录里就用 `/grill-me`（同一个面试引擎，不留文档）。
2. **面试中出现对话回答不了的问题**，按问题类型派探针：
   - 要查外部事实（模型能力边界、API 文档、定价、context 限制）→ `/research` 后台调研，主线程继续面试；
   - 要问的信息在别人脑子里（终端用户的真实期望、合规约束、数据权限）→ `/to-questionnaire` 生成一份可以发出去的问卷；
   - 要跑起来才知道（状态机手感对不对、模型能不能稳定抽出这个字段、UI 长什么样）→ `/handoff` 出去，`/prototype` 做一次性验证，`/handoff` 带回答案。
3. **想法大到装不下**（greenfield 智能体应用、巨大的功能面）→ 不用 `/grill-with-docs` 开场，用 `/wayfinder`：把迷雾画成一张决策 ticket 地图，一次解决一个，产出决策而不是交付物。地图清晰后交给 `/to-spec`。
4. **澄清完了，要形成初步计划** → `/to-spec` 把已对齐的对话编译成 spec（它明确禁止重新面试），再 `/to-tickets` 拆成带 blocking edges 的垂直切片 ticket。到这里"初步计划"就成形了，后面才是 `/implement` 等构建阶段的事。
5. **应用上线后，原始需求从外部涌入** → `/triage` 把 bug report 和 feature request 推过状态机，产出 agent-ready 的 brief，再汇入主流程。

不要做的事：不要跳过面试直接 `/to-spec`（它只编译已有对话，信息没对齐时产出的是空壳）；不要把 `/wayfinder` 的地图直接连进 `/implement`（路由明确说这会丢掉决策间的链接细节，应先过 `/to-spec` 收拢）；不要对 `/to-tickets` 产出的 ticket 再跑 `/triage`（它们天生 agent-ready）。

## 为什么

- **面试协议自带需求工程的纪律。** `/grilling` 按设计树逐轮问完整个 frontier，每题带推荐答案；最关键的是 fact/decision 分离：能查到的事实 agent 自己去查，只有决策才问人。这条纪律在智能体应用上特别值钱，因为这类项目最容易犯的错就是拿"模型应该能做到吧"去问需求方。
- **智能体应用特有的一类需求是自主权边界，而且正好有两层机制接住。** 单次交互层面，grilling 的 fact/decision 分离就是在划"agent 自己定还是问人"；项目层面，`/wayfinder` 给每个决策 ticket 标 HITL（人在环）或 AFK（agent 独自），明确治理 agent 的自主权限。锁下来的边界属于难逆转决策，`/domain-modeling` 会把它写成 ADR。
- **可行性问题不是问用户的问题。** "模型能不能稳定做到 X"是 fact，走 `/research`（一手来源）或 `/prototype`（跑起来看）解决。`/prototype` 的 logic 分支产出双击即开的单文件 demo，让非技术需求方亲手操作后再拍板，比文字描述可靠得多。
- **spec 对抗两件事。** 一是对抗重新面试的浪费（`to-spec` 明令禁止 interview）；二是对抗偷懒：user stories 要求"extremely extensive"。对智能体应用，这份长清单里应包含失败路径：模型答错、不确定、拒绝、幻觉时，应用分别怎么表现。
- **wayfinder 的 "Plan, don't do" 就是需求工程的边界。** 它只产决策、不产交付物，地图清晰即交接。这正是"摸索意图、形成初步计划"和"开工建造"的分界线。

## 继续阅读

- [完整的三层 skill 映射表](./skill-mapping.md)
- [主流程总览（ask-matt 路由）](../../skills/engineering/ask-matt/SKILL.md)
- [grilling 的面试协议](../../skills/productivity/grilling/SKILL.md)、[wayfinder 的决策地图](../../skills/engineering/wayfinder/SKILL.md)
- [Skill Graph 模式](../../_digest/patterns/skill-graph.md)、[调用模型](../../_digest/system/invocation-model.md)
- 只想把整套流程跑起来、不关心需求工程细节：[05：完整工程工作流](../05_comprehensive-install-for-serious-engineers/answer.md)
