# research

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/research/SKILL.md)

## 一句话

启动一个**后台 agent**去调研一个问题，主会话继续工作。产物是一份有引用的 Markdown 文件。

## 调用方式

- **model-invoked**（无 `disable-model-invocation`，trigger：想调研某个主题、收集文档/API 信息、委托阅读工作）
- 参数：无

## 核心机制

整个 skill 只有一段简短的 prompt，核心指令：

1. **只用一手来源**——官方文档、源代码、spec、第一方 API。不允许二手改写。
2. **每个声明追溯到源头**——"Follow every claim back to the source that owns it."
3. **产物是一份 Markdown 文件**——存放在 repo 已有的笔记约定位置。

这是一个**极简 skill**——它信任后台 agent 自己有做 research 的能力，只定义了边界（一手来源、有引用、写文件）。

## 设计意图

`research` 的价值不在方法论的深度，而在**并发**。它让 research 不阻塞主会话——你在等 research 结果的时候可以继续做别的事。

在 `ask-matt` 的路线图中，`research` 是 standalone——不在主流程中，但 research 产出的文件可以作为输入进入 `grill-with-docs`。

## 依赖关系

- **依赖**：无（除了 Agent tool 本身）
- **被依赖**：无
- **独立可用**：是。整个 engineering 里最独立的 skill。

## 关键洞察

1. **"一手来源"是这个 skill 唯一的硬约束**。没有这个约束，它就是 "让 agent 去 Google 一下"——模型凭参数知识就能给答案，但那些答案不可靠。一手来源把它变成了真正的调研。
2. **它极度简短（794 bytes，engineering 里最短的几个之一）**。但它解决了一个真实的问题——在 agent 环境中，同步等 research 是浪费 context window。后台 agent 是更聪明的资源利用。
3. **它没有指定文件格式、目录结构、或调研方法**——和 `teach`、`triage` 的详细规范相比，`research` 极度信任 agent 的判断。这是有意为之：不同的调研问题需要不同的方法，过度规范反而限制。
