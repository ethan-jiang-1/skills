# 补充：自动触发 vs slash command

你说的"自动触发不靠谱，slash 更可靠"——完全正确。这也是这个 repo 设计的一部分。

## 两种触发方式

| | 自动触发（model-invoked） | Slash command（user-invoked） |
|---|---|---|
| **怎么触发** | 模型看到 description 匹配当前任务，自主决定调用 | 你输入 `/skill-name` |
| **可靠性** | 不可靠——模型可能没触发、触发错了、触发晚了 | 可靠——你决定什么时候用什么 |
| **context cost** | description 每轮都在 context 里 | 零——description 不进入模型视角 |

## 这套 skill 的应对：disable-model-invocation

`writing-great-skills` 的立场很明确：

> "Pick model-invocation only when the agent must reach the skill on its own, or another skill must. If it only ever fires by hand, make it user-invoked and pay no context load."

所以 23 个 skill 里 14 个是 user-invoked——**设计者本身就不信任自动触发**。只有必须被其他 skill 调用（如 `grilling` 被 `grill-me`、`triage`、`improve-codebase-architecture` 调用）或模型确实需要自主触达的（如 `diagnosing-bugs`）才设为 model-invoked。

## 你不信任自动触发是对的

slash command 是确定性的人为决策，自动触发是概率性的模型判断。这套 skill 体系的选择和你是一致的：能 user-invoked 的都 user-invoked 了。
