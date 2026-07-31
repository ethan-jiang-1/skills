# 补充：这套 skill 的 context 开销精算

## 按 invocation 模式分类

### User-invoked（零 context load，13 个）

`ask-matt`、`grill-with-docs`、`grill-me`、`handoff`、`teach`、`writing-great-skills`、`triage`、`improve-codebase-architecture`、`setup-matt-pocock-skills`、`to-spec`、`to-tickets`、`wayfinder`、`implement`

这些 skill 的 description 在模型视角里**不存在**。只有你输入 `/skill-name` 时才会加载 body。装多少都不占 context。

### Model-invoked（占 context，9 个）

`grilling`、`diagnosing-bugs`、`prototype`、`research`、`tdd`、`domain-modeling`、`codebase-design`、`code-review`、`resolving-merge-conflicts`

每个 description 大约 100 tokens。9 个全装 ≈ **900 tokens**。对于 200K 的 context window 来说不到 0.5%。

## 结论

这套 skill 被刻意设计为 **user-invoked 占大多数**。这本身就回答了你的担心——设计者知道 model-invoked skill 的 description 有 context cost，所以只有真正需要被模型自主触达或被其他 skill 调用的才设为 model-invoked。能 user-invoked 的都 user-invoked 了。
