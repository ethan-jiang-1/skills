# Patterns

这里不是按 skill 罗列功能，而是抽取 Matt 反复使用的设计手法：怎样把 agent 的工作拆开、怎样保存状态、怎样避免它跳过关键判断，以及何时让多个 agent 协作。

![六个模式如何共同组织一套 skill 系统](./figures/patterns-map.svg)

六个模式分成两层：**Thin Wrapper** 与 **Disclosed Reference** 是单个 skill 内部的拆分和加载原则；另外四个模式把这些局部构件组织成跨 skill、跨 session、甚至跨 agent 的系统。先理解基础层，再读系统层，会比把六篇当作平行清单更容易形成结构。

## 先从哪读

| 你想回答的问题 | 从这里开始 | 接着读 |
|---|---|---|
| 一个 skill 为什么要拆成 wrapper 与 engine？ | [Thin Wrapper](./thin-wrapper.md) | [Skill Graph](./skill-graph.md) |
| 一个长流程如何由多个小 skill 组成？ | [Skill Graph](./skill-graph.md) | [Artifact Boundary](./artifact-boundaries.md) |
| 怎么让 agent 不要过早猜测、实施或宣布完成？ | [Decision Gate](./decision-gates.md) | [Artifact Boundary](./artifact-boundaries.md) |
| 什么该留在 `SKILL.md`，什么该移到旁边的文件？ | [Disclosed Reference](./disclosed-reference.md) | [Thin Wrapper](./thin-wrapper.md) |
| 什么时候值得派 subagent，结果怎样收敛？ | [Subagent Orchestration](./subagent-orchestration.md) | [Artifact Boundary](./artifact-boundaries.md) |

## 六个模式

### 基础的拆分与加载

- [Thin Wrapper](./thin-wrapper.md) — 给人一个不新增模型可见 description 的入口，同时把可复用逻辑留给 model-invoked engine。
- [Disclosed Reference](./disclosed-reference.md) — 用带触发条件的 context pointer，把只在特定分支需要的内容按需加载。

### 把工作组织成系统

- [Skill Graph](./skill-graph.md) — 入口、流程、共享 vocabulary 和旁路探针组成有汇合点的工作图，而不是一堆孤立命令。

  ![从意图到交付的技能图](./figures/skill-graph.svg)
- [Artifact Boundary](./artifact-boundaries.md) — context 是临时工作内存；spec、ticket、ADR 和 handoff 是可跨 session / agent 的持久接口。

  ![上下文如何穿过 artifact boundary](./figures/artifact-boundaries.svg)
- [Decision Gate](./decision-gates.md) — 把“先验证、再决定、后行动”落实为状态、所有者、可检查 predicate 与失败出口。

  ![一个行动 gate 的组成](./figures/decision-gates.svg)
- [Subagent Orchestration](./subagent-orchestration.md) — 父 agent 保留控制面与最终判断，worker 负责输入输出封闭的 legwork，并以不同形式收敛结果。

  ![父 agent 与不同 worker 模式的关系](./figures/subagent-orchestration.svg)

## 怎么读图

图里的箭头表示信息或工作状态的流动，不表示所有 skill 每次都必须走这条路线。实线通常是主流程或明确的交接；虚线表示共享的 vocabulary、规则或按需加载的 reference。每张图都故意省略了页面正文中的例外、来源和操作细节，后者以对应模式页为准。

所有图均为仓库内的 SVG 源文件，位于 [`figures/`](./figures/)。需要调整术语或布局时直接编辑 SVG，不需要重新生成位图。

要把这些模式放回完整工作流，读 [系统总览](../system/README.md)；要从具体任务反查 skill，读 [技能索引](../skills/README.md)。
