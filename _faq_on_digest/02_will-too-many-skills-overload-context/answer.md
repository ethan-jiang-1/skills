# A

**不全装。这套 skill 本身就设计为按需选择的，不是全装的。**

但即使全装了，也不是所有 skill 都会占 context。关键在于 **user-invoked vs model-invoked 的区分**：

- **User-invoked skill（`disable-model-invocation: true`）**：零 context load。description 不给模型看，只出现在你的 slash command 列表里。这 22 个 skill 里大部分（13 个）是 user-invoked。
- **Model-invoked skill**：description 每轮都在 context 里。每个大约占 ~100 tokens。22 个全装的话，model-invoked 的实际只有 9 个——大约 900 tokens，不算多。

所以这套 skill 的 context 开销本身就不大。但社区确实在讨论 skill 数量膨胀的问题（见补充文件）。

Matt Pocock 本人明确主张**按需加载优于全量加载**，甚至定义了 "smart zone"（~120K tokens）——超过这个窗口模型推理质量会下降。他的建议是：只装你实际用的，用 `/handoff` 在 session 间传递上下文，不要把所有东西堆在一个窗口里。
