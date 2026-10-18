# 当 context 真的成为约束时，怎样处理？

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [Artifact Boundary](../../_digest/patterns/artifact-boundaries.md)

不要用没有测量依据的“每个 skill 几百 token”或某个统一窗口阈值做决策。真正的约束可能来自代码库、工具输出、对话历史、model-invoked descriptions，或它们的组合；不同 harness 的实现也不相同。

## 先识别是哪一层膨胀了

| 现象 | 优先动作 |
| --- | --- |
| 任务本身包含太多未决问题 | 缩小当前决策，或用 `/wayfinder` 把大问题拆成决策地图。 |
| 对话已经积累了大量已确定事实 | 先把结论写进 artifact；要跨 harness / 跨目录 / 交给同事时用 `/handoff` 带走上下文，同 harness 同目录只是太长时用 `/compact`。 |
| 只在少数项目使用部分流程 | 使用 `npx skills` 的选择性安装，而不是让每个项目都带相同集合。 |
| 模型反复给出不合适的流程建议 | 直接调用人类入口，并检查 model-invoked description 是否覆盖了真正的触发条件。 |

## 不要为了省 context 损坏调用边界

把一个需要被多个流程复用的协议强行改成 user-invoked，可能省掉 description 的持续成本，却让 wrapper 和其他 skill 无法到达它。反过来，把每个人类决策入口都改成 model-invoked，会让模型代替人做本应显式确认的选择。

先保留正确的访问控制，再用 artifact、session 边界和选择性文件安装处理实际的容量问题。`/handoff` 的价值正是在这里：把已确定的上下文从对话窗口变成可引用、可审查的文件，而不是让每个新 session 重新猜测。

平台侧的诊断应以当前 harness 的官方文档、实际 context 指标或可复现的会话观察为准。FAQ 不把外部 issue、宣传数字或旧版本行为当作这套系统的稳定事实。
