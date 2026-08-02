# 选择性安装时，哪些关系必须一起考虑？

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [调用模型](../../_digest/system/invocation-model.md)

“独立”不代表一个 skill 永远不需要项目约定、测试环境或人类判断。这里说的是它在执行时是否会调用另一个 skill，或是否依赖 `/setup-matt-pocock-skills` 建立的项目配置。

## 先建立项目约定

以下工程流程需要 issue tracker 和标签约定，安装后应先在目标 repo 中运行一次 `/setup-matt-pocock-skills`：

- `/triage`
- `/to-spec`
- `/to-tickets`

`/code-review` 也会从项目的 issue tracker 配置寻找原始 spec；如果这个配置不存在，它会要求补齐。`/wayfinder` 在没有配置 tracker 时可以退回本地 Markdown tracker，但完整协作体验仍应先完成 setup。

这一步是**项目初始化**，不是安装方式。机制见 [安装与分发](../../_digest/system/installation.md)。

## 入口与可复用协议

| 你想直接使用的入口 | 同时应具备的 skill | 原因 |
| --- | --- | --- |
| `/grill-me` | `/grilling` | `grill-me` 是人类入口，访谈协议在 `grilling`。 |
| `/grill-with-docs` | `/grilling`、`/domain-modeling` | 在访谈中同时维护领域语言与 ADR。 |
| `/implement` | `/tdd`、`/code-review` | 实现过程在合适的 seam 使用 TDD，并在提交前审查。 |
| `/triage` | `/grilling`、`/domain-modeling`（需要澄清时） | 外部请求不清楚时，triage 会进入访谈和领域建模。 |
| `/wayfinder` | `/grilling`、`/domain-modeling`；按 ticket 类型再加 `/research` 或 `/prototype` | 决策地图根据问题类型调用相应协议。 |

这些不是“同一时刻全部加载”的关系，而是可达性关系。user-invoked 入口只能由人显式进入；它可以要求 model-invoked skill 执行可复用协议，反方向不成立。

## 可以先单独使用的能力

例如 `/diagnosing-bugs`、`/tdd`、`/research`、`/prototype`、`/codebase-design` 和 `/resolving-merge-conflicts` 没有一个固定的前置入口。它们仍可能要求仓库、测试命令、外部文档或合并状态本身存在。

`/ask-matt` 也可以单独安装，作为“当前情境该走哪条路”的路由器；它能解释整个系统的流程，但不会自动把未安装的 skill 加进项目。

## 最稳妥的选择顺序

1. 先确定任务入口，例如实现、诊断、访谈或 triage。
2. 加上这个入口明确会调用的可复用 skill。
3. 如果流程要读写 tracker、标签或领域文档，加入并运行 `/setup-matt-pocock-skills`。
4. 用一次真实任务验证流程，而不是根据固定的“最小名单”猜测。

当前调用边界以对应的 [`SKILL.md`](../../skills/engineering/ask-matt/SKILL.md) 为准；更完整的机制解释见 [调用模型](../../_digest/system/invocation-model.md)。
