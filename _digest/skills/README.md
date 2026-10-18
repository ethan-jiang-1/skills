# 技能索引

这里收录 promoted buckets 中全部 skill 的解读。不要先背名字：先根据当前情境找到入口，再沿流程理解它依赖的共享能力。

标记说明：**U** = user-invoked，只有人显式触发；**M** = model-invoked，人和模型都可触发。这个标记描述可达性，不代表重要程度。

## 我现在该从哪里开始

| 当前情境 | 入口 | 下一站 |
|---|---|---|
| 不知道该选哪个 skill | [`ask-matt`](./engineering/ask-matt.md) **U** | 它根据情境给出路径 |
| 有一个代码库里的想法，需要先想清楚 | [`grill-with-docs`](./engineering/grill-with-docs.md) **U** | 小工作进 `implement`；大工作进 `to-spec` |
| 没有代码库，只想把计划或决定问透 | [`grill-me`](./productivity/grill-me.md) **U** | 得到共同理解后自行选择后续 |
| 原始 bug report、请求或外部 PR 堆积 | [`triage`](./engineering/triage.md) **U** | agent-ready issue → `implement` |
| 有一个难复现、会抛错或变慢的问题 | [`diagnosing-bugs`](./engineering/diagnosing-bugs.md) **M** | 证据闭环 → 修复与回归测试 |
| 项目太大，一个 session 看不清路径 | [`wayfinder`](./engineering/wayfinder.md) **U** | 决策地图清晰后 → `to-spec` |
| 整份 spec 已切成 tickets，想一口气并行实现 | [`implement-spec`](./engineering/implement-spec.md) **U** | implementer subagent 跨 frontier 并发 → integration branch → 一次 `code-review` |
| 需要验证状态模型或看见 UI 才能决定 | [`prototype`](./engineering/prototype.md) **M** | 把答案带回原流程，保留原型 pointer |
| 需要查官方文档或一手资料 | [`research`](./engineering/research.md) **M** | 带 citation 的 Markdown artifact |
| 代码越来越难改，想主动维护架构 | [`improve-codebase-architecture`](./engineering/improve-codebase-architecture.md) **U** | 候选 idea → `grill-with-docs` |
| 要跨 harness、跨目录 repo、交给同事，或 mid-phase 分叉（同 harness 同目录换 session 用 `/compact`） | [`handoff`](./productivity/handoff.md) **U** | 一份可携带的交接文档；在 fresh session 读取 |
| 一次 session 跑完，想改进 agent 的工作环境 | [`retro`](./engineering/retro.md) **U** | 环境改进建议（按严重程度排序）→ 下次构建起步更好 |
| 需要配外部服务、CI secret 或 dashboard | [`wizard`](./engineering/wizard.md) **M** | 生成交互式 bash 向导，捕获全部分步值 |
| 需要别人提供信息才能继续 | [`to-questionnaire`](./productivity/to-questionnaire.md) **U** | 产出结构化问卷发给对应的人 |
| agent 的消息没跟上，需要重新表达 | [`wait-what`](./productivity/wait-what.md) **U** | 用简洁英语和 `GLOSSARY.md` 术语 re-pitch（多份词表时按 `GLOSSARY-MAP.md` 定位） |
| 想系统学习一个主题 | [`teach`](./productivity/teach.md) **U** | 建立跨 session 的学习工作区 |
| 想设计或改进 skill 或 agent 文档 | [`writing-for-agents`](./productivity/writing-for-agents.md) **M** | 使用统一词汇检查信息层级和失败模式 |

## 主流程

| 阶段 | Skill | 输入 | 输出 |
|---|---|---|---|
| 对齐 | [`grill-with-docs`](./engineering/grill-with-docs.md) **U** | 模糊想法 + 现有代码库 | 共同理解、glossary、ADR |
| 稳定计划 | [`to-spec`](./engineering/to-spec.md) **U** | 已经讨论清楚的 conversation | 面向整体工作的 spec |
| 切片 | [`to-tickets`](./engineering/to-tickets.md) **U** | spec、plan 或 conversation | 带 blocking edge 的 tracer-bullet tickets |
| 实现（串行） | [`implement`](./engineering/implement.md) **U** | 一个清晰 spec 或 ticket | 通过测试和审查的 commit |
| 实现（并行） | [`implement-spec`](./engineering/implement-spec.md) **U** | 整份 spec + ticket task graph | integration branch 上的整份实现 |
| 收尾 | [`pr`](./engineering/pr.md) **M** | 一个要写 PR body 的改动 | Summary + Evidence + Merge Danger 三段 PR |
| 复盘 | [`retro`](./engineering/retro.md) **U** | 刚结束的 coding session | 对 agent 环境的改进建议 |

`implement` 自己保持很薄：它在既定 seam 上驱动 [`tdd`](./engineering/tdd.md) **M**，完成后调用 [`code-review`](./engineering/code-review.md) **M**。这体现了“编排决定顺序，共享 skill 拥有规则”。`implement-spec` 是实现阶段的并行替代：同样的共享 skill（每个 implementer 各自驱动 `tdd`），编排从“逐 ticket 人驱动”换成“task graph + frontier 并发”，收尾改为在 integration branch 上跑一次 `code-review`。`pr` 和 `retro` 是主流程新增的两个收尾动作：`pr`（model-invoked）在写 PR 时自动塑形 body，`retro` 在 session 结束时改进环境，供下一次构建起步。

## 共享引擎与词汇层

这些 skill 经常被其他流程复用，不一定需要人先记住：

| Skill | 角色 |
|---|---|
| [`grilling`](./productivity/grilling.md) **M** | 逐轮 frontier 访谈、带推荐答案的共享访谈协议 |
| [`tdd`](./engineering/tdd.md) **M** | red → green 循环纪律（refactor 属 review 阶段）与测试质量 |
| [`code-review`](./engineering/code-review.md) **M** | Standards / Spec 两轴并行审查 |
| [`domain-modeling`](./engineering/domain-modeling.md) **M** | 项目领域语言、`GLOSSARY.md` 和 ADR 的单一来源 |
| [`codebase-design`](./engineering/codebase-design.md) **M** | deep module、interface、seam、locality 等设计词汇 |

## 设置与系统入口

| Skill | 角色 |
|---|---|
| [`setup-matt-pocock-skills`](./engineering/setup-matt-pocock-skills.md) **U** | 为工程流程配置 tracker、triage 标签和文档位置 |
| [`ask-matt`](./engineering/ask-matt.md) **U** | 面向人的 router，把情境映射到 flow |

## 怎样读单篇解读

每篇解读保持同一骨架，但阅读时不必从头读到尾：

1. **一句话**：先判断它是否解决你的问题。
2. **调用方式**：确认是人触发还是模型可自主触发。
3. **核心机制**：理解实际协议或状态转换。
4. **设计意图**：理解为什么采用这种边界，而不只是怎么操作。
5. **依赖关系**：看它在系统中的上游、下游和共享能力。
6. **关键洞察**：提取可迁移到其他 skill 或系统的原则。

解读页顶部会链接对应的 `SKILL.md`。行为细节以源码为准；这里负责解释结构和设计理由。
