# Skill Graph 模式

## 是什么

Matt 把这套东西组织成一张 **skill graph**，不是一份互不相干的 slash-command 清单。`ask-matt` 明确把 skill 分为一条 main flow、会并入 main flow 的 on-ramp、standalone 工具，以及运行在下方的 vocabulary layer；这是一张按工作意图和产物流动组织的图。 [来源：`ask-matt`](../../skills/engineering/ask-matt/SKILL.md#L9-L12)

![从意图到交付的技能图](./figures/skill-graph.svg)

这个图的关键不是让所有工作强行走同一路，而是让每种起点都在合适的位置汇入同一条“可交付”主线。`triage` 产出 agent-ready issue，`wayfinder` 在路线清晰后交给 `/to-spec`，而不是自己越权直接实现。 [来源：`ask-matt`](../../skills/engineering/ask-matt/SKILL.md#L44) [来源：`ask-matt`（wayfinder → to-spec）](../../skills/engineering/ask-matt/SKILL.md#L50-L52)

## 节点不是同一种东西

图中至少有四种角色，设计新的 skill 前先问它属于哪一种：

| 角色 | 职责 | 例子 |
|---|---|---|
| **入口 / router** | 帮人选择路径，不复制执行逻辑 | `ask-matt` |
| **共享 primitive 或 vocabulary layer** | 提供可被多个 flow 复用的行为或术语 | `grilling`、`domain-modeling`、`codebase-design` |
| **流程节点** | 把一种工作状态转成下一种状态 | `to-spec`、`to-tickets`、`implement` |
| **旁路探针** | 为主流程回答一个不能只靠对话解决的问题 | `prototype`、`research` |

这不是任意的分类。`ask-matt` 将 `domain-modeling` 和 `codebase-design` 明定为“在其他 skill 下方运行”的词汇单一事实来源；`prototype` 和 `research` 则是回答具体问题后把证据带回主流程的 detour。 [来源：`ask-matt`](../../skills/engineering/ask-matt/SKILL.md#L60-L65) [来源：`ask-matt`（prototype/research）](../../skills/engineering/ask-matt/SKILL.md#L85-L86)

## 抽象边界怎么切

Matt 的切法首先不是按文件、技术栈或团队拆，而是按 **独立触发** 和 **序列风险** 拆：一个行为有自己的 leading word、需要被其他 skill 调用时，按 invocation 拆；后续步骤会诱使 agent 草率完成当前步骤时，按 sequence 拆。 [来源：`writing-for-agents`](../../skills/productivity/writing-for-agents/SKILL.md#L56-L59) [来源：`writing-for-agents/SKILL-MECHANICS.md`（invocation 拆分）](../../skills/productivity/writing-for-agents/SKILL-MECHANICS.md#L16-L18)

因此，一个深的 flow 可以保持很短：`implement` 只声明“在既定 seam 使用 `/tdd`、完成后 `/code-review`、再提交”，并不重写 TDD 或 review 的规则。共享语义留在它们各自的 skill，编排只描述何时接上。 [来源：`implement`](../../skills/engineering/implement/SKILL.md#L7-L15) 这与 [Thin Wrapper](thin-wrapper.md) 的单入口/单引擎拆分是同一条原则在更大粒度上的应用。

## 为什么 router 很重要

user-invoked skill 省 context，但人要记住它们；`writing-for-agents` 的答案不是把每个 skill 都变成 model-invoked，而是增加一个 user-invoked router。 [来源：`writing-for-agents/SKILL-MECHANICS.md`](../../skills/productivity/writing-for-agents/SKILL-MECHANICS.md#L20-L22) `ask-matt` 因此不是帮助文档，而是图的 **human-facing index**：它写明何时走哪条边、何时停在一个分支、何时换 session。

## 可以迁移的写法

1. 先画出工作从“输入”到“可交付结果”的图，再为稳定、可复用的边界命名 skill；不要先按想到的命令名堆目录。
2. 每个 flow skill 只保留编排责任，领域术语、测试纪律、访谈协议等放到能被多处调用的 primitive/reference。
3. 给用户一个 router，描述 **起点、分支条件、汇合点和终点**；仅列技能名称不是路由。
4. 新 skill 必须能说清它在图里产生什么、消费什么、下一站是什么。说不清时，它往往还只是某个既有 skill 的分支或 reference。

## 常见误读

- **“这是严格流水线。”** 不是。`ask-matt` 明确保留 standalone、on-ramp 和 prototype/research detour；图有主线，但不是单链。 [来源：`ask-matt`（main flow）](../../skills/engineering/ask-matt/SKILL.md#L13-L26) [来源：`ask-matt`（on-ramps，L40）](../../skills/engineering/ask-matt/SKILL.md#L40) [来源：`ask-matt`（standalone，L79）](../../skills/engineering/ask-matt/SKILL.md#L79)
- **“每个 skill 都该独立完成任务。”** 不是。`grill-with-docs` 只有一行，恰恰因为它复用 `/grilling` 和 `/domain-modeling`，避免两处协议漂移。 [来源：`grill-with-docs`](../../skills/engineering/grill-with-docs/SKILL.md#L1-L7)
