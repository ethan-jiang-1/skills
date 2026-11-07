# 怎样把整套工程工作流用起来？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [系统总览](../../_digest/system/README.md)

## 直接回答

2026-10（v1.3.2）之后，托管路线覆盖四个 harness。Claude Code：

```bash
claude plugin install mattpocock-skills@claude-plugins-official
```

Codex、Copilot CLI、VS Code 从本仓库自己的 marketplace 安装，命令见[安装与分发](../../_digest/system/installation.md#六条路线)。如果需要在项目中拥有并修改这些文件，或想只选一部分，使用 `npx skills@latest add mattpocock/skills`；Gemini CLI 走 `gemini skills install` 的复制安装。无论走哪条路径，第一次在一个 repo 中使用工程工作流前，都运行一次 `/setup-matt-pocock-skills`。

完整安装不是”每个任务都跑一遍全部能力”。它给你的是一个有主流程、入口匝道、旁路和共享词汇层的系统；当前任务只走其中相关的路径。

托管路线的更新是自动的：Claude Code 官方 marketplace 默认 auto-update；本仓库 marketplace 的三条路线在 `plugin.json` 版本变化时重装。`sync-plugin-version.mjs` 在每次 release 时从 `package.json` 同步 plugin version，所以“合并 version 提交”就是“用户拿到新版”。复制安装（Gemini、`npx skills`）的更新由你手动控制——重跑命令，或运行 `npx skills@latest update`（整包更新见根 README）。

## 用流程理解集合

| 情境 | 人类入口 | 之后通常发生什么 |
| --- | --- | --- |
| 有一个新想法，并且已有代码库 | `/grill-with-docs` | 访谈与领域建模，必要时进入 spec 和 tickets。 |
| 没有代码库，或只是想讨论计划 | `/grill-me` | 用共享的 `/grilling` 协议澄清想法。 |
| 讨论已足够清楚，准备交付多 session 工作 | `/to-spec` → `/to-tickets` | 把已达成的理解变成 spec 与有阻塞关系的垂直切片。 |
| 已有 spec 或 ticket，要开始构建 | `/implement` | 在合适的 seam 使用 `/tdd`，结束前运行 `/code-review` 并提交。 |
| 外部 issue 或 PR 进入系统 | `/triage` | 验证、分类、补齐 agent-ready brief，再进入相应构建路径。 |
| 遇到难以解释的 bug | `/diagnosing-bugs` | 先复现、缩小、验证假设，再修复并加回归测试。 |
| 工作大到一个 session 无法看清 | `/wayfinder` | 建立决策地图，逐个解决前沿问题，路径清晰后再 hand off。 |
| 需要配外部服务、CI secret 或走 dashboard | `/wizard` | 生成交互式 bash 向导，你一步步跟着做——agent 碰到人机边界时自动触发。 |
| 需要别人提供信息才能继续 | `/to-questionnaire` | 把 gap 变成结构化问卷发给对应的人。 |
| agent 的消息没跟上 | `/wait-what` | 让 agent 用简洁英语和 context 术语重新表达刚才的内容。 |
| 想持续降低代码库复杂度 | `/improve-codebase-architecture` | 发现深模块机会，把值得做的改进重新送入主流程。 |

不知道入口时，`/ask-matt` 是人为路由器。它把“记住所有命令”变成“记住一个入口”，但由人决定进入哪条需要显式确认的流程。

## 三个容易遗漏的层

1. **项目约定层。** `/setup-matt-pocock-skills` 写下 tracker、triage 标签和领域文档的位置，让多个工程 skill 读同一套约定。
2. **可复用协议层。** `/grilling`、`/domain-modeling`、`/tdd`、`/code-review` 等不是每次都手动输入的入口，却是多个流程共享的纪律。
3. **artifact 层。** spec、ticket、ADR、`GLOSSARY.md` 和 handoff 文件让理解越过 session 边界，而不是依赖模型记住整段聊天。

## 继续阅读

- [完整工作流全景](./the-full-workflow.md)
- [完整集合和选择性安装不是能力等级](./vs-minimal.md)
- [系统总览](../../_digest/system/README.md)
- [Skill Graph](../../_digest/patterns/skill-graph.md)
