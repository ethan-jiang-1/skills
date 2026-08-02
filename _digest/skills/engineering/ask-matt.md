# ask-matt

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/ask-matt/SKILL.md)

## 一句话

整个 skill 体系的**路由表**——你不知道该用哪个 skill 的时候，输入 `/ask-matt`，它会根据你的情况告诉你该走哪条路。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：无

## 核心机制

`ask-matt` 把体系中所有 user-invoked skill 组织成一张路线图：

**主流程（idea → ship）：**
1. `/grill-with-docs` — 面试 + 建领域模型（有 codebase）
2. 可选：`/prototype` 旁路（通过 `/handoff` bridge 进出）
3. 分叉：
   - 多 session → `/to-spec` → `/to-tickets` → 每个 ticket 独立 `/implement`
   - 单 session → 直接 `/implement`
4. `/implement` 内部驱动 `/tdd`，最后跑 `/code-review`

**大型迷雾工作（greenfield / 大功能，一个 session 装不下）：**
- → `/wayfinder` — 把工作画成 decision ticket 的地图，一次解决一个。这是体系里认知负荷最高的 flow。map 清晰后 hand off 回主流程的 `/to-spec`（→ `/to-tickets` → `/implement`）。和 `/grill-with-docs`（单 session 的 idea）对照：wayfinder 产的是 decisions 不是 deliverables。
- 它与 `/triage`、`/diagnosing-bugs` 一样属于 on-ramp：先把不同形态的未知转成主流程可消费的工作，再在合适位置汇入。

**匝道（外部输入 → 主流程）：**
- 积压的 bug/request → `/triage` → agent-ready tickets → `/implement`
- 东西坏了 → `/diagnosing-bugs` → 修好后可选 hand off 给 `/improve-codebase-architecture`
- **边界**：triage 只处理你没创建、原始进入的东西。`/to-tickets` 产出的 ticket 已经 agent-ready——**不要 triage**。

**代码健康（维护）：**
- `/improve-codebase-architecture` → 找到 deepening 候选项 → 产生 idea → 进入主流程的 `/grill-with-docs`

**词汇层（运行在其他 skill 之下）：**
- `/domain-modeling` — 领域语言
- `/codebase-design` — 深模块设计词汇

**独立工具（完全在主流程之外）：**
- `/grill-me` — 无 codebase 的面试入口
- `/prototype` — 需要实际跑起来才能回答的问题（也可作旁路）
- `/research` — 后台调研
- `/resolving-merge-conflicts` — 合并冲突（"永远 resolve，绝不 abort"）
- `/teach` — 状态化学习
- `/writing-great-skills` — 写 skill 的元技能

**前置条件（首次跑 engineering 流程之前）：**
- `/setup-matt-pocock-skills` — 一次性配置 issue tracker、triage labels、domain docs。不跑它，`triage`、`to-spec`、`to-tickets`、`code-review` 跑不起来；`wayfinder` 是软依赖——未配置 tracker 时回退到本地 markdown。

**跨 session（context 管理）：**
- `/handoff`（fork）— 压缩当前上下文成文档，交给一个全新的 agent session
- compact（续）— 在同一 session 内压缩继续
- **不要在 phase 中途 compact**——agent 会迷失方向。handoff 是 fork，compact 是续，别混用
- 主流程 1-3 步在一个 context window 内完成（smart zone: ~120k tokens）
- 接近上限时 `/handoff`，不要 push degraded
- `/implement` 每个 ticket 开独立 session

## 设计意图

`ask-matt` 解决的是 **cognitive load 问题**。当 user-invoked skill 多到记不住时，你需要一个 router——你只需要记住 `/ask-matt` 一个名字，它能告诉你去哪。

这是 `writing-great-skills` 中描述的 router pattern 的典范实现：
- user-invoked（description 不常驻模型索引）
- 列出所有其他 user-invoked skill
- 不是简单的列表——而是编排成**流（flow）**，描述了 skill 之间的关系和先后顺序

## 依赖关系

- **依赖**：引用了几乎所有 skill。但这些都是 prose 引用，不是硬依赖——如果某个 skill 没安装，它仍然能告诉你该用那个 skill，只是你实际用不了。
- **被依赖**：无（user-invoked skill 不能被其他 skill 调）
- **独立可用**：是——它只是文本文档。但引用指向的 skill 不存在的话它就是一张指向不存在目的地的地图。

## 关键洞察

1. **它是整个体系中唯一能看到全局的 skill**。每个 skill 只知道自己的职责和它调用的 skill。`ask-matt` 知道所有 skill 以及它们之间怎么协作。
2. **"Flow" 的概念比 "list" 强大得多**。不是"这里有 22 个 skill 你随便挑"，而是"你现在的情况 → 走这条路 → 第一步、第二步、第三步"。Flow 降低了选择成本。
3. **Context hygiene 部分把 context window 当作一等资源来管理**。smart zone 的概念、handoff vs compact 的区分、单 session 内不中断——这些不是 afterthought，而是被编码进了主流程的设计中。
