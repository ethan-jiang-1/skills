# to-questionnaire

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/productivity/to-questionnaire/SKILL.md)

## 一句话

把"需要别人提供信息才能继续"的场景变成一个**结构化的调查问卷**——问的不是 subject（你不了解的事），而是 **send**（发给谁、需要拿回什么）。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：无
- 手动调用——它是 standalone 入口，不在主流程内；它的产出作为输入回到 `/grill-with-docs` 或 `/to-spec`。

## 核心机制

`to-questionnaire` 反其道而行——不是 interview 用户关于 subject（用户自己也不知道），而是 interview 用户关于 **send**。三步骤：

### 1. Who is it going to?

在一轮交互中确定接收人的角色、专业领域和与用户的关系。这决定了问卷的语气和需要携带多少上下文。

### 2. What do you need back?

在一轮交互中列出用户无法自己解决、需要从这个接收人获取的具体决策或事实。结束时拿到一个清单：用户走时必须能做什么或决定什么。

### 3. Write the questionnaire

根据步骤 1-2 中确定的 gap 撰写问题，按重要性从高到低排列（异步意味着可能只能拿到一轮回复）。超过几个问题后按 `##` 主题分组。输出到当前目录的 `to-questionnaire-<slug>.md`。

### 文档模板

一份发现问卷，结构如下：

- **Purpose**：为什么存在这份问卷，依赖它做什么决策。
- **From/To/How your answers will be used**：明确三方关系。
- **Context**：一段话让没在用户脑子里待过的接收人能进入状态。
- **How to answer**：截止时间和工作量预期；部分答案和"不知道"也有用。
- **问题**：按 `##` 主题分组，每个问题一个想法（绝不用复合问题），每个问题下有回答 stub，只在可能被误读时才加一行*为什么这个问题重要*。
- **Anything else?**：结尾开放式 catch-all。

## 设计意图

`to-questionnaire` 解决的是 pipeline 中的一种**外部依赖阻塞**——不是在代码里、不是在用户的脑子里，而是在**别人**的脑子里。`/grilling` interview 用户挖掘决策，`/to-questionnaire` 则是当决策依赖的信息不在 room 里时的出口。

它是 `/grill-me` 的反面：grill-me interview 用户关于 subject，to-questionnaire interview 用户关于 send，然后把问题对准 gap。

## 依赖关系

- **依赖**：无。纯 prompt，不需要外部文件或脚本。
- **被依赖**：ask-matt 路由的 Standalone 区块列出——与 `/grill-with-docs`、`/to-spec` 接续
- **独立可用**：是。

## 关键洞察

1. **"Grill the send, not the subject"是这个 skill 最聪明的设计决策**。用户不知道答案——如果知道就不需要问卷了。但用户知道自己要发给谁、需要拿回什么。问对问题让 agent 能写出一份有用的问卷。
2. **异步优先排序**（最重要的在最前面）是现实主义的——不是所有人都能或愿意每道题都回。把关键问题放前面最大化一轮回复的收益。
3. **是 pipeline 的"等待外部输入"阶段的正式化**。在 to-questionnaire 之前，"需要问别人"意味着阻塞。现在它是一个产出物——一份文件可以发出去，用户继续干别的事。
