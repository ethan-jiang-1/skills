# grill-with-docs

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/grill-with-docs/SKILL.md)

## 一句话

和 `grill-me` 使用同一个面试引擎（`grilling`），但多了**状态化输出**——面试过程中持续更新 `GLOSSARY.md`（领域 glossary）和 ADR（架构决策记录）。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：无
- 整个 `SKILL.md` 正文只有一行：`Call the Skill tool twice, for "grilling" and "domain-modeling".`（2026-09 #878 之前是 `Run a /grilling session, using the /domain-modeling skill.`）

## 核心机制

`grill-with-docs` 是 `grilling` 引擎的**另一个 wrapper**——和 `grill-me` 共用同一个面试协议（逐轮 frontier 访谈、❓/➡️ 固定格式、fact 自己查、decision 问用户），但同时在面试过程中运行 `domain-modeling`：

- 每当一个领域术语被确定 → 立刻写入 `GLOSSARY.md`
- 当一个难逆转的架构决策做出（改主意成本有意义） → 写入 `docs/adr/`
- 这意味着面试不只是"聊清楚了"，而是**留下了可被后续 agent 消费的结构化产物**

## 设计意图

在 `ask-matt` 的主流程中，`grill-with-docs` 是第一步——它是 idea → ship 流程的**起点**。和 `grill-me`（无 codebase、无持久化）不同，`grill-with-docs` 假设你**在一个有代码库的项目中**，并且产出的决策需要被后续步骤（`to-spec`、`to-tickets`、`implement`）消费。

关键设计选择：
- **不自己写面试逻辑**——委托给 `grilling`。这是 thin-wrapper 模式的又一个实例。
- **面试和领域建模同时进行**——不是先面试完再建模。因为面试过程中术语被 sharpen 的时刻，就是建模的正确时机。
- **产品是 GLOSSARY.md + ADR**——不是一份对话总结。这些文件是持久化的、可被后续 agent 读取的结构化知识。

## 依赖关系

- **依赖**：`grilling`（面试引擎）、`domain-modeling`（领域建模 discipline）
- **被依赖**：主流程的后续步骤预期读取它产出的 `GLOSSARY.md` 和 ADR
- **独立可用**：不能——需要 `grilling` 和 `domain-modeling` 一起安装

## 关键洞察

1. **它是整个体系主流程的入口**。`ask-matt` 的路线图第一步就是它。如果你有一个 codebase 和一个 idea，从这里开始。
2. **"边面试边写文档"这个设计很关键**。不是分两个阶段，而是交织在一起。因为术语被精确化的那一刻，就应该被记录——延迟记录意味着可能忘记或记错。
3. **它是 thin-wrapper 模式最有野心的实例**：一行 `SKILL.md`，通过两次 Skill tool 调用同时驱动两个 model-invoked skill（`grilling` + `domain-modeling`），产出持久化的领域知识。wrapper 薄，但效果不小。
