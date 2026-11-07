# handoff

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/productivity/handoff/SKILL.md)

## 一句话

把当前对话压缩成一份交接文档，让另一个 agent 可以无缝接手继续工作。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：可选（`argument-hint: "What will the next session be used for?"`）——描述下一个 session 的关注点

## 核心机制

交接文档写入操作系统的临时目录（不在当前 workspace）：`$TMPDIR`，没有就用 `/tmp`，Windows 用 `%TEMP%`；写完还要报告最终路径（2026-10 #1184 把这条写死，agent 不再猜）。包含几个关键设计：

1. **建议 skill 列表**：文档中有一个 "suggested skills" 部分，告诉接手 agent 应该 invoke 哪些 skill。这是一个很细的设计——不只是传信息，还传方法。
2. **去重**：不重复写已经被其他 artifact 捕获的内容（spec、plan、ADR、issue、commit、diff）。用路径或 URL 引用即可。避免信息腐烂。
3. **脱敏**：自动剔除 API key、密码、PII 等敏感信息。
4. **可聚焦**：如果用户传了参数（比如"下一个 session 主要做 UI"），文档会围绕这个关注点来组织。

## 设计意图

Claude Code 的对话是有长度限制的。当对话需要**被携带到别处**时——换 harness、换目录 / repo、交给同事，或 mid-phase 分叉出去做一件小事——`handoff` 把"上下文"变成一份可带走的文档（同 harness、同目录、只是太长时，`ask-matt` 的 phase 边界决策树把它判给 `/compact`）。这解决了 agent 协作中的核心问题：**怎么让一个不知道之前发生了什么的新 agent 快速进入状态**。

几个设计选择值得注意：
- 写入 **OS temp 目录** 而不是 workspace——交接文档是临时的、一次性的，不应该污染项目仓库。
- **建议 skill** 部分——交接的不只是"做了什么"，还包括"应该用什么工具继续"。这是从信息传递升级到了方法传递。
- **去重**——避免交接文档变成"所有东西的副本"。单一信息源是 `writing-for-agents` 的核心原则。

## 依赖关系

- **依赖**：无。完全自包含。
- **被依赖**：无。
- **独立可用**：是。拷出去就能用。

## 关键洞察

1. **handoff 本质上是一个"上下文编译器"**——把当前对话的隐含上下文编译成结构化的、可传递的文档。它解决的问题和 `teach`（状态化学习）是同一类：怎么让 agent 的状态跨 session 持久化。
2. **"建议 skill"部分是把 meta 信息编入了交接文档**——不只是"我们做了什么"，还有"你应该怎么继续做"。这让接手 agent 不只是被动的读者，而是被引导的执行者。
3. **OS temp 目录的选择说明设计者非常在意边界**：workspace 是项目的长期记忆，temp 是对话的短期记忆。不混淆两者。
