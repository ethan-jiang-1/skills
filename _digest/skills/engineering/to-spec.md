# to-spec

## 一句话

把当前对话**直接合成**为一份 spec（规格说明书，可能以前叫 PRD），发布到 issue tracker。不做面试——只是把已经讨论过的内容结构化。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：无
- 明确禁止面试："Do NOT interview the user — just synthesize what you already know."

## 核心机制

`to-spec` 把对话上下文中已经存在的信息编译成一份结构化的 spec：

1. **Problem Statement** — 从用户视角描述问题
2. **Solution** — 从用户视角描述方案
3. **User Stories** — 一个**极长**的编号列表（"extremely extensive"）
4. **Implementation Decisions** — 模块、接口、schema、API 契约（不写具体文件路径）
5. **Testing Decisions** — 测试策略、哪些模块需要测、codebase 中的先例
6. **Out of Scope** — 明确不做什么
7. **Further Notes** — 补充说明

spec 直接发布到 issue tracker，加上 `ready-for-agent` 标签——意味着它已经是 agent-ready 的，不需要经过 triage。

## 设计意图

在 `ask-matt` 的主流程中，`to-spec` 位于 `grill-with-docs` 之后。此时对话中已经积累了大量的上下文（面试的问答、澄清的术语、做出的决策），`to-spec` 的角色是**把这些隐含的知识显式化**。

几个设计选择值得注意：
- **不面试**——因为面试已经在 `grill-with-docs` 阶段做完了。再问一遍是浪费。
- **术语从 PRD 统一为 spec**——"(you may know this document as a PRD)" 桥接句保留了旧术语，但规范名称是 spec。PRD 是偏产品管理的行话，spec 更通用、更工程化。
- **发布时直接加 ready-for-agent 标签**——这条 spec 本身就是 agent-ready 的，不需要再走 triage。triage 是给"外部来的 raw issue"用的。
- **user stories 要"极长"**——这是刻意对抗 model 的偷懒倾向。短的 user story 列表通常意味着 model 跳过了细节。

## 依赖关系

- **依赖**：`setup-matt-pocock-skills`（硬依赖——需要知道 issue tracker 在哪、用什么标签）
- **被依赖**：`to-tickets`（下一步就是把 spec 拆成 tickets）
- **独立可用**：需要先跑 `setup-matt-pocock-skills`

## 关键洞察

1. **"不面试"是最重要的设计决策**。它明确了 `to-spec` 的责任边界：编译已有信息，而不是收集新信息。收集在 `grill-with-docs` 阶段已经完成了。
2. **spec 是桥**——连接"聊清楚了"和"开始拆 tickets"。没有 spec，对话里的信息就只是对话，无法被后续的 `implement` 消费。
3. **User stories 的 "extremely extensive" 要求是刻意对抗 premature completion**。model 倾向于写 3-5 条就停——这个措辞明确说不可以。
