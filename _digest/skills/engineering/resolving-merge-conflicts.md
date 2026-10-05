# resolving-merge-conflicts

> **Archived（2026-09，上游 v1.3.0 / PR #1120）**：此 skill 已从插件、README 与 ask-matt 路由中移除，上游明确"没有东西替代它"——agent 直接处理进行中的 merge/rebase 冲突，不再需要专门 skill。docs 页按新惯例（promoted skill 被 outright 删除时页面保留并标注 archived）继续在线。本文保留作历史解读，不再随上游更新；相关路由已从 [ask-matt](./ask-matt.md) 与 [技能索引](../README.md) 摘除。

> [技能索引](../README.md) · 源码 SKILL.md（已随 skill 删除）

## 一句话

解决进行中的 git merge/rebase 冲突——理解每个冲突方为什么做了修改，保留双方意图，不发明新行为。

## 调用方式

- **model-invoked**（无 `disable-model-invocation`，trigger：resolve merge/rebase conflict）
- 参数：无

## 核心机制

五步流程，极其直接：

1. **See current state** — 看 git 历史和冲突文件
2. **Find primary sources** — 理解每个冲突方**为什么**做了修改（commit message、PR、原始 issue）
3. **Resolve each hunk** — 尽量保留双方意图。不兼容时，选符合 merge 目标的那一方，注明权衡。**不发明新行为。**
4. **Run automated checks** — typecheck → tests → format
5. **Finish the merge/rebase** — stage + commit，rebase 则继续直到所有 commit 被 rebase

一条硬规则：**"Always resolve; never `--abort`."**

## 设计意图

这是 engineering 里最"标准"的 skill——没有创新性的方法论，只有务实的最佳实践。但它有几个值得注意的立场：

- **"不发明新行为"**——冲突解决者不是第三个作者。责任是合并已有意图，不是创造第三个。
- **"理解为什么"**——不是只看 diff，而是追溯 commit message、PR、issue。这防止了"看起来合理但违背原始意图"的解决。
- **"Always resolve; never abort"**——强迫前进。abort 意味着从头再来，浪费了已经投入的理解成本。

## 依赖关系

- **依赖**：无。最独立的 skill 之一。
- **被依赖**：无
- **独立可用**：是。

## 关键洞察

1. **"Always resolve; never --abort" 是一个强姿态**。没有例外。它迫使 agent 面对冲突而不是逃避。
2. **它的简短（921 bytes）反映了它的单一职责**。不像 `diagnosing-bugs` 那样有丰富的方法论，merge conflict 是一个相对机械的任务——但"理解为什么"这个要求把它从机械提升到了有判断的。
3. **它是体系中少数直接操作 git 的 skill**——大多数 engineering skill 操作的是设计、文档、或测试，不是版本控制本身。
