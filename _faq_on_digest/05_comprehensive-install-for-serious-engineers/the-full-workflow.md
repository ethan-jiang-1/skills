# 完整工程工作流全景

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [Skill Graph](../../_digest/patterns/skill-graph.md)

下面这张文字地图表达的是“常见去向”，不是硬编码的流水线。每个箭头都应由当前任务、已确定的 artifact 和人的判断决定。

```text
                         /setup-matt-pocock-skills
                                （每个 repo 一次）
                                         |
                                         v
  新想法 ──> /grill-with-docs ──> /to-spec ──> /to-tickets ──> /implement
                |                                  |               |
                |                                  |               +--> /tdd
                |                                  |               +--> /code-review
                |                                  |               +--> commit
                |
                +--> /handoff -> /prototype -> /handoff
                      （只有问题需要可运行答案时）

  外部 issue / PR ──> /triage ──> agent-ready brief ──> 合适的构建路径

  难 bug ───────────> /diagnosing-bugs ─────────────> fix + regression test

  迷雾中的大工作 ───> /wayfinder ──> 决策地图 ──> 路径清晰后 hand off

  架构改进机会 ─────> /improve-codebase-architecture ──> 新想法入口
```

## 主流程：从理解到实现

有代码库的新想法从 `/grill-with-docs` 开始：它不仅澄清目标，也通过 `/domain-modeling` 把稳定术语和关键决定写进 `GLOSSARY.md` 与 ADR。需要可运行证据的问题可以暂时 hand off 到 `/prototype`；已经解决的事实再回到主线程，而不是携带整个实验过程。

当对话已经形成可执行的理解时，`/to-spec` 只综合已有信息，不重新面试。`/to-tickets` 再把工作拆成有阻塞关系的垂直切片。`/implement` 负责构建、反馈循环、审查和提交。

## 两条入口匝道

`/triage` 面对的是从外部到来的 issue 或 PR。它先验证、分类和补齐请求，而不是把未经证实的陈述直接交给实现流程。

`/diagnosing-bugs` 面对的是“东西已经坏了”。它以复现、最小化、假设和证据为主线；如果结论指向更深的设计问题，再把改进带回主流程，而不是把诊断过程伪装成 feature 规划。

## 需要更大视野时

`/wayfinder` 处理的是路线尚不清楚、一个 session 装不下的工作。它生成并逐个解决**决策 ticket**，不是直接把大项目拆成待写的代码。地图把路径弄清后，实际构建再转给 spec、tickets 或实现流程。

`/improve-codebase-architecture` 是持续维护入口。它识别值得加深的模块边界，经过人的选择和澄清后，将真实的改进机会送回主流程。

贯穿所有路径的是共享语言与 artifact 边界：前者降低沟通歧义，后者让下一次 session 可以从结论继续，而不是从回忆开始。
