# triage

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/triage/SKILL.md)

## 一句话

把外部来的 issue 和 PR 推进一个**状态机**——分类、验证、必要时面试——最终产出一个 agent 能直接拿起来干的 brief。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：自然语言描述意图（"Show me anything that needs my attention"、"Let's look at #42"、"Move #42 to ready-for-agent"）
- 前置配置 `setup-matt-pocock-skills`（未配置时会要求先跑一次 setup，不会硬失败）

## 核心机制

`triage` 定义了一个 **五状态状态机**：

```
unlabeled → needs-triage → needs-info → needs-triage (reporter 回复后)
                         → ready-for-agent
                         → ready-for-human
                         → wontfix
```

加上两个分类角色：`bug` / `enhancement`。

几个补充机制：

- **Needs-info 模板**：发给 reporter 的 triage notes 结构固定——"**What we've established so far**"（grilling 中已确认的东西，防止丢失）+ "**What we still need from you**"（具体可操作的问题，不许写"please provide more info"）。
- **Resuming a previous session**：如果 issue/PR 上已有 triage notes，先读、检查 reporter 是否回答了遗留问题、呈现更新后的图景再继续——**不要重复问已解决的问题**。triage 是跨 session 有状态的。
- **Quick state override**：维护者说"把 #42 移到 ready-for-agent"，直接照办（确认要做的改动后），**跳过 grilling**。

每个 issue 的处理流程是五步：

1. **Gather context** — 读 issue 全文、探索代码库、检查是否已经实现了（redundancy check）、检查 `.out-of-scope/` 是否已经 reject 过类似请求
2. **Recommend** — 向 maintainer 建议分类和状态，附带代码库摘要
3. **Verify the claim** — 对 bug，复现它；对 PR，checkout 验证 diff。确认、否定、或信息不足
4. **Grill（如果需要）** — 同时运行 `grilling` 和 `domain-modeling`，把模糊的需求面试清楚
5. **Apply the outcome** — 发布 agent brief、needs-info 模板、或 wontfix（含 `.out-of-scope/` 记录）

对于 PR：**"a PR is an issue with attached code"**——同样的状态机、同样的角色、同样的状态，但有几个标注 "for a PR" 的差异（PR 有自己的处理 delta）。

## 设计意图

`triage` 是 `ask-matt` 路线图中的**匝道**——处理不是你自己创建的、原始状态进入系统的工作项。和 `to-tickets`（产生 agent-ready tickets）不同，`triage` 处理的是**外部输入**：bug report、feature request、外部 PR。

关键设计：
- **`.out-of-scope/` 知识库**：被拒绝的 enhancement 不是直接关掉就完了——写入 `.out-of-scope/`，让未来的 triager 能立刻发现"这个已经被 reject 过了"。这是制度性记忆。**注意边界：只有被 reject 的 enhancement（非 bug）才写进去——bug 永远不进 `.out-of-scope/`**（"已经实现了"而关闭的也不写）。写错会污染去重知识库，造成未来 triage 误判。
- **Agent brief 禁止写文件路径和行号**：因为它们会过时。brief 描述接口、类型、行为契约——耐久的，不腐烂的。
- **每个 AI 生成的评论必须以 disclaimer 开头**：透明度机制。
- **Redundancy check 按领域概念搜索**，不按请求的原话搜索——避免 reporter 不知道功能已经存在的情况。

## 依赖关系

- **依赖**：`setup-matt-pocock-skills`（前置配置——issue tracker 配置和 label 映射）、`grilling`（面试阶段）、`domain-modeling`（面试阶段）
- **被依赖**：产出 agent-ready issue，供 `implement` 消费
- **独立可用**：需要先跑 setup

## 关键洞察

1. **状态机是一种强约束**。每个 issue 必须恰好有一个 category role 和一个 state role。冲突的状态要 flag。这让 triage 不是随意的"看看 issue"，而是一个有明确规则的流程。
2. **`.out-of-scope/` 是这个体系里最被低估的设计**。它解决了开源维护中最痛苦的问题——重复拒绝同样的 feature request。一次写入，永久去重。
3. **Agent brief 的耐久性原则和 `to-tickets` 的 ticket 模板是一致的**：不写文件路径、不写代码片段（除非来自 prototype 的决策编码）。整个体系共享同一个"信息不腐烂"的设计原则。
