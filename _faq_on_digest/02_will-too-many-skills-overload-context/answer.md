# 装很多 skill 会不会压垮 context？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [调用模型](../../_digest/system/invocation-model.md)

## 直接回答

不要用“安装了多少个目录”直接判断 context 风险。关键是每个 skill 是 **user-invoked** 还是 **model-invoked**：前者的 description 不进入模型的常驻可达索引；后者用持续可见的 description 换取模型的自主发现能力。无论哪种，真正执行时都仍会加载相应 skill 的正文。

这意味着完整 plugin 集合不是“所有 `SKILL.md` 正文同时塞进窗口”。但 model-invoked skill 也不是零成本，且具体的注入格式、token 数和发现策略随 harness、版本和模型而变。不要把某个固定 token 估算当成安装策略。

## 选择完整集合还是选择性安装

| 你的意图 | 合理选择 |
| --- | --- |
| 想在 Claude Code 中订阅这套完整、托管的工程系统 | 使用 plugin；它有意发布完整 promoted 集合。 |
| 只需要某一条流程，或想把文件改成团队自己的协议 | 使用 `npx skills` 选择所需入口和依赖。 |
| 对单个会话的 context 特别敏感 | 优先缩短任务范围、把已确定的事实写进 artifact，再按需选择文件安装的 skill；只有要跨 harness / 跨目录 / 交给同事时才 `/handoff`，同 harness 同目录换 session 用 `/compact`。 |

选择性安装解决的是**可达集合与认知负担**，不只是 token 数。完整集合适合想获得统一工作流的人；选择性集合适合已经清楚自己只会使用哪些路径的人。两者都不是普适的“唯一正确答案”。

## 自动触发不是确定性路由

model-invoked skill 让模型有机会根据 description 发现一个协议，它不是“必然正确调用”的保证。涉及目标、范围、发布或用户意图的入口，本仓库通常保留为 user-invoked，让人显式决定进入时机；可复用的诊断、研究、测试等协议才更适合模型自主触达。

所以，重要的人工决策应直接调用相应 skill，例如 `/grill-with-docs`、`/to-spec` 或 `/implement`。模型的建议可以帮助发现，不应替代你对流程入口的选择。

## 继续阅读

- [当前 user-invoked 与 model-invoked 分类](./user-vs-model-invoked-breakdown.md)
- [当 context 真的成为约束时怎样处理](./community-discussion.md)
- [调用模型：机制、权限与 router](../../_digest/system/invocation-model.md)
- [选择性安装与依赖](../01_how-to-install-only-some-skills/answer.md)
