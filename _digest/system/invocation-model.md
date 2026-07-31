# 调用模型

## 一句话

每个 skill 只能是两种身份之一：**user-invoked**（只有人打字才能触发）或 **model-invoked**（模型可以自主触发）。这个选择决定了 skill 的可见性、可达性和上下文成本。

## 两种模式

| | user-invoked | model-invoked |
|---|---|---|
| **触发方式** | 只有人输入 `/skill-name` | 人可以输入，模型也可以自主触发 |
| **Claude Code frontmatter** | `disable-model-invocation: true` | 不设置（默认） |
| **Codex 层（`agents/openai.yaml`）** | `policy.allow_implicit_invocation: false` | 不设 policy 块（默认允许隐式调用） |
| **description 受众** | 人（浏览 slash command 列表时看到） | 模型（每轮都在 context 里） |
| **context load** | 零 | 有（description 占用每轮的 context window） |
| **cognitive load** | 有（人必须记住这个 skill 存在） | 零（模型替你记住） |
| **能被其他 skill 调用吗** | 不能（任何 skill 都无法触达另一个 user-invoked skill） | 能 |

## 双 harness 层（Claude Code + Codex）

从这次上游同步开始，每个 skill 除了 `SKILL.md` 还有一个 `agents/openai.yaml` 伴随文件：

```yaml
interface:
  display_name: "Ask Matt"          # Codex skill picker 里的显示名
  short_description: "Find the right skill or workflow"
policy:
  allow_implicit_invocation: false  # 仅 user-invoked skill 有
```

两个 harness 各自用自己的方式把 user-invoked skill 排除在模型可达范围之外——Claude Code 用 `disable-model-invocation: true`，Codex 用 `policy.allow_implicit_invocation: false`。**两边必须保持同步**：一个 skill 要么在两个 harness 里都是 user-invoked，要么都不是。`agents/openai.yaml` 的 `interface` 字段是给 Codex 的 UI 元数据（skill picker 里显示什么名字、什么描述）。

## 核心权衡：context load vs cognitive load

这是 `writing-great-skills` 里最核心的设计决策：

- **Model-invoked** 让 skill 可以被模型自主触达，但每轮对话都要付出 context load——description 文本一直占着窗口。
- **User-invoked** 零 context load，但代价是人必须记住这个 skill 存在，并且手动输入。skill 多了以后，cognitive load 会累积。

所以默认策略是：**只有模型确实需要自主触达、或者其他 skill 需要调用它的时候，才设为 model-invoked。如果只是人手动用的，就设 user-invoked。**

## 依赖规则

从 `invocation.md`：

> 一个 user-invoked skill 可以调用 model-invoked skill，但永远不能触达另一个 user-invoked skill。

这就是为什么 `grill-me`（user-invoked）能把工作委托给 `grilling`（model-invoked）——但反向不行。也是为什么 `ask-matt`（user-invoked router）只能*建议*人输入什么命令，而不能自动帮你调用。

## Router skill：解决 cognitive load 的方案

当 user-invoked skill 多到人记不住时，引入一个 **router skill**（也是 user-invoked）：一个 skill 列出所有其他 skill 的名字和使用场景。人只需要记住 router 的名字（比如 `/ask-matt`），就能找到所有别的 skill。

这和 model-invoked 的 "模型替你索引" 形成了对称方案：
- 模型用 description 索引 → model-invoked
- 人用 router 索引 → user-invoked + router

## 关键洞察

1. **这个二分法是整个体系最根本的设计决策**。它直接塑造了 skill 的颗粒度（什么时候拆出一个 model-invoked skill）、依赖关系（谁可以调谁）、和 wrapper 模式（user-invoked 入口 → model-invoked 引擎）。
2. **context load 是稀缺资源**。description 每多一个字，就多占一点 context window。所以 model-invoked 的 description 要极其精炼——只写触发词和必要的 reach 条件。
3. **"不能被其他 skill 调"这个限制是故意的**。它让 user-invoked skill 成为真正的"终端入口"——只有人能决策进入。这也意味着，任何需要被其他 skill 复用的逻辑，必须放在 model-invoked skill 里。
