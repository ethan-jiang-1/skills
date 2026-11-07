# to-tickets

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/to-tickets/SKILL.md)

## 一句话

把 spec（或任何计划、或当前对话）拆成**垂直切片**的 tracer-bullet ticket，每个 ticket 显式声明它的 **blocking edges**（阻塞边），发布到已配置的 tracker——本地 markdown 文件或真实 tracker。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：可选（可以传 spec 路径、issue URL，或直接用当前对话）
- 前置配置 `setup-matt-pocock-skills`（需要知道 tracker 配置；未配置时会要求先跑一次 setup，不会硬失败）

## 核心机制

`to-tickets` 的核心概念是 **tracer bullet（曳光弹）**：每个 ticket 是一个薄的垂直切片，贯穿所有集成层（schema → API → UI → tests），大小限制在**一个 fresh context window** 内。

```
❌ 水平切片（不做）：
  Ticket 1: 数据库 schema
  Ticket 2: API 层
  Ticket 3: UI 层

✅ 垂直切片（做这个）：
  Ticket 1: 用户注册全链路（schema → API → UI → tests）
  Ticket 2: 用户登录全链路（schema → API → UI → tests）
```

五步流程：

1. **Gather context** — 从对话或传入的引用（spec 路径、issue URL）收集上下文
2. **Explore codebase（可选）** — 理解当前状态、领域词汇、ADR，找 prefactor 机会
3. **Draft 垂直切片** — 每个 ticket 显式声明 blocking edges（"哪些 ticket 必须先完成"）。**wide refactor 例外**：当改动是机械性的、横跨整个 codebase（如改列名）时，走 **expand-contract** 模式——expand（新形式与旧形式并存）、migrate（按 blast radius 分批迁移）、contract（清掉旧形式）。分批无法各自保持绿时用 **integration branch**。
4. **Quiz 用户** — 展示每个 ticket 的标题、blocked by、**what it delivers**，迭代粒度与 blocking edges。核心问题："does each ticket only depend on tickets that genuinely gate it?"
5. **Publish** — 要么写成本地文件（`.scratch/<feature-slug>/issues/<NN>-<slug>.md`，按依赖顺序编号，带 `Status: ready-for-agent`），要么发到真实 tracker（用原生 blocking 关系）。如果来源是一个已有的 issue，把每张 ticket 做成它的 **sub-issue**（tracker 文档给命令）；blocker 用原生边表达时，ticket 正文省略 `## Blocked by`。打 `ready-for-agent` 标签。**不要 close 或修改任何 parent issue**——即使传入了 parent 的 URL。

发布后工作从 **frontier** 开始：任何 blocker 全完成的 ticket。

## 设计意图

垂直切片的哲学来自软件交付的最佳实践：水平切片在任何一层完成之前都没法 demo，垂直切片完成就能跑通。Agent 也适用同样的逻辑——每个 ticket 是一个 agent 可以独立拿起、独立完成、独立验证的工作单元。

关键设计：
- **Blocking edges 是 first-class 概念**——不只是模板里的一行，而是拆解步骤的核心。ticket 之间必须显式声明依赖，确保可以按拓扑顺序执行。
- **"ready-for-agent" 标签**——tickets 天生就是 agent 可领取的（agent-grabbable by construction）。
- **先 prefactor**——"Make the change easy, then make the easy change。"拆 ticket 之前，先看有没有重构能让后续实现更简单。
- **本地文件输出是轻量替代**——没有真实 tracker 时，ticket 就是一个文件，路径约定、编号约定让它同样可被 agent 拾取。
- **ticket 描述不写具体文件路径和代码**——因为它们会过时。只有 prototype 产出的关键决策片段可以内联。

## 依赖关系

- **依赖**：`setup-matt-pocock-skills`（前置无条件——没有 tracker 配置时，它会让你先跑一次 setup；本地 markdown 文件本身就是 setup 配置的输出选项之一，不是绕过 setup 的豁免）
- **被依赖**：产出的 ticket 被 `implement` 逐张消费、被 `implement-spec` 当 task graph 并行消费；是 `to-spec` 的下游（spec → tickets）
- **独立可用**：调用本身可以，但首次使用前仍应跑一次 setup（决定 ticket 落在本地文件还是真实 tracker）

## 关键洞察

1. **垂直 vs 水平切片是最核心的概念**。这也是最容易出错的地方——model 倾向于按层拆分（"先做数据库，再做 API"），但这个 skill 明确禁止。
2. **wide refactor 例外是务实的妥协**。有些改动天生是水平的（改列名、换类型系统），硬切垂直切片反而造作。expand-contract 给了这类改动一个名字和流程。
3. **"sized to fit in a single fresh context window" 是新的硬约束**——ticket 的粒度直接对应 agent 的认知容量，这是把 context window 当一等资源的又一例证。
