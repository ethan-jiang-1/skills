# 调用模型

## 一句话

每个 skill 在可达性上只有两种身份：**user-invoked** 只能由人显式触发，**model-invoked** 既能由人触发，也能由模型或其他 skill 触发。这个选择同时决定依赖方向、description 的受众和持续的模型可见成本。

## 两种模式

| | user-invoked | model-invoked |
|---|---|---|
| **谁能触发** | 只有人输入 skill 名称 | 人或模型 |
| **Claude Code frontmatter** | `disable-model-invocation: true` | 省略该字段 |
| **Codex metadata** | `policy.allow_implicit_invocation: false` | 省略 `policy` 块 |
| **description 受众** | 浏览命令列表的人 | 判断是否调用的模型 |
| **持续的模型可见成本** | description 不进入模型的常驻可达索引 | description 参与模型的 skill 发现 |
| **主要发现负担** | 人记住，或通过 router 查找 | 模型根据 description 发现；人仍可直接调用 |
| **能否被其他 skill 触发** | 不能 | 能 |

“user-invoked 的 context load 为零”是一个简写：它指 **该 skill 的 description 不产生持续的模型可见成本**。人显式调用之后，skill body 仍然需要加载和执行。

同样，model-invoked 也不是“人的 cognitive load 为零”。模型承担了主要发现工作，但人仍要判断建议是否合适，也可能主动输入 skill 名称。

## 两个 harness 的同一个语义

每个 skill 目录除 `SKILL.md` 外，还有一个 `agents/openai.yaml`：

```yaml
interface:
  display_name: "Ask Matt"
  short_description: "Find the right skill or workflow"
policy:
  allow_implicit_invocation: false
```

- Claude Code 从 `SKILL.md` frontmatter 的 `disable-model-invocation` 判断是否允许模型触发。
- Codex 从 `agents/openai.yaml` 的 `policy.allow_implicit_invocation` 判断同一件事。
- `interface.display_name` 和 `interface.short_description` 是 Codex skill picker 的界面元数据。

两边必须表达同一个身份：一个 skill 要么在两个 harness 中都只能由人触发，要么在两个 harness 中都允许模型触发。

## 核心权衡：Context Load 与 Cognitive Load

- **Model-invoked** 用持续可见的 description 换取自主发现和可复用性。
- **User-invoked** 不让 description 常驻模型可达索引，但把发现负担交给人。

选择标准不是“这个 skill 是否重要”，而是：

> 模型是否需要自主发现它，或者其他 skill 是否需要触发它？

如果答案是否定的，就用 user-invoked；如果答案是肯定的，model-invoked 才值得承担持续的 description 成本。

## 可达性不变量

最重要的规则不是“谁通常会调用谁”，而是谁在机制上可达：

```text
人 ───────────────→ user-invoked
人或模型 ─────────→ model-invoked
user-invoked ─────→ model-invoked
任何 skill ──X───→ user-invoked
```

所以，一个 user-invoked skill 可以在正文中要求运行 model-invoked skill，但任何 skill 都不能替人触发另一个 user-invoked skill。

这条边界让 user-invoked skill 成为真正的人类入口：进入该流程本身就是一个由人拥有的决定。

## 依赖如何表达（Skill tool 调用）

2026-09 的 #878/#880 之后，`.agents/invocation.md` 把跨 skill 依赖的写法固定为四条规则：

1. **显式调用工具，不写斜杠散文**。operative 指令（skill 自己的步骤要求 agent 现在就去跑另一个 skill）统一写 `Call the Skill tool with "grilling"`——命名工具比"在散文里丢一个 `/name` 祈祷模型读成命令"命中率更高，且去掉 `/` 前缀后反而更 harness-neutral。（例外：`implement` 仍写 `/tdd`、`/code-review`，未在 #878 的迁移清单内。）
2. **一次调用只吃一个 skill**。需要两个 skill 的步骤写 `Call the Skill tool twice, for "grilling" and "domain-modeling"`，而不是"call it with X and Y"（后者读起来像一次调用带两个参数）。
3. **只对 model-invoked 目标成立**。前置条件是 user-invoked skill 时（典型：`setup-matt-pocock-skills`），写 `tell the user to run /setup-matt-pocock-skills`——这是给人类行动的指令，永远不是 Skill tool 调用。#880 修的正是 #878 没检查这条时留下的五个反向调用。
4. **Router prose 不受此约束**。`ask-matt` 和 bucket README 只是在给人列举可选项，不调用任何东西，所以保留 `/skill` 式名字作为普通标签。

同一个文件还划了一条"被动 vs 主动"的界线（Passive vs active domain work）：仅仅**读取** `GLOSSARY.md` 取词汇，只是一句 prose pointer，不是 `domain-modeling` skill；只有主动的 build/sharpen 纪律（挑战术语、构造边界案例、写 ADR、随手更新 `GLOSSARY.md`）才算是它。换句话说，"读某个文件"人人可做，不构成对某个 skill 的调用；"改变状态"才需要调用对应的 skill。

## Thin Wrapper 为什么出现

当一套逻辑既需要一个易记的人类命令，又需要被其他流程复用时，通常拆成：

- **user-invoked wrapper**：给人稳定入口，只负责编排。
- **model-invoked engine**：拥有可复用协议，允许其他 skill 触发。

`grill-me` 与 `grilling` 是典型例子。前者是人类入口，后者是共享访谈引擎。wrapper 不复制面试规则，因此行为只有一个事实来源。

## Router 怎样降低人的发现负担

user-invoked skill 增多后，人不可能记住所有名字和关系。router 本身也是 user-invoked，但它把“记住所有 skill”压缩成“记住一个入口”：

```text
人记住 /ask-matt
  → router 按情境给出 flow
  → 人决定进入哪个 user-invoked skill
```

model-invoked 和 router 是两种不同索引：

- 模型通过 description 索引 model-invoked skill。
- 人通过 router 索引 user-invoked skill。

router 只能建议下一条 user-invoked 命令，不能越过人直接触发它。

## 关键洞察

1. **调用身份是访问控制，不是分类标签。** 它决定依赖图中哪些边真实存在。
2. **description 同时是文案和索引。** 对 model-invoked skill，它必须覆盖真正不同的触发分支，同时足够短。
3. **复用要求可达性。** 需要被多个流程共享的协议必须 model-invoked；只需人手动进入的流程应把发现成本交给 router。
4. **wrapper 与 router 都在管理边界。** wrapper 分开入口和引擎，router 在不扩大模型权限的前提下降低人的记忆负担。
