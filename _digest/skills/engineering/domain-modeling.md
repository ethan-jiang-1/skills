# domain-modeling

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/domain-modeling/SKILL.md)

## 一句话

**主动构建和维护**项目的领域模型（glossary + ADR）——不是被动读取，而是挑战术语、发明边界场景、在决策形成的瞬间写下来。

## 调用方式

- **model-invoked**（无 `disable-model-invocation`，trigger：讨论代码库术语、写/改 `GLOSSARY.md`、记录/改 ADR）
- 参数：无

## 核心机制

`domain-modeling` 是"词汇层"——它运行在其他 skill **之下**。核心活动：

1. **Challenge against the glossary** — 用户用的术语和 `GLOSSARY.md` 里的定义冲突？立刻指出。
2. **Sharpen fuzzy language** — "account" 到底是 Customer 还是 User？要求精确。
3. **Discuss concrete scenarios** — 发明边缘场景来探测概念之间的边界。
4. **Cross-reference with code** — 用户说的和代码做的不一致？指出来。
5. **Update GLOSSARY.md inline** — 术语一确定就立刻写进去，不攒着。
6. **Offer ADRs sparingly** — 只有同时满足三个条件才写 ADR：难逆转（"Hard to reverse"——改主意的成本有意义，不是绝对不可逆）、没有上下文会令人惊讶、经过了真实的权衡。ADR-FORMAT.md 给了 7 类具体符合条件的决策做操作参照：架构形状、集成模式、带锁定的技术选择、边界/范围决策、刻意偏离显而易见路径、代码里看不见的约束、非显而易见的被拒备选方案。

文件结构支持单上下文和多上下文（monorepo）两种模式。

## 设计意图

`domain-modeling` 区分了**被动消费** glossary（"读一下 GLOSSARY.md"——任何 skill 都能做）和**主动构建** glossary（挑战、sharpen、写 ADR——这是 `domain-modeling` 的职责）。这个区分在 `SKILL.md` 中明确写出：

> "Merely reading GLOSSARY.md for vocabulary is not this skill: that's a one-line habit any skill can do. This skill is for when you're changing the model, not just consuming it."

关键设计：
- **ADR 格式极其极简**："An ADR can be a single paragraph." 默认模板没有任何 section——只有标题和 1-3 句话。与工业界 heavy ADR 模板（MADR、Nygard 格式）形成对照；源码没有点名这些模板，这个对比是解读补充。哲学："价值在于记录决策被做出了以及为什么——不在于填 section。"
- **GLOSSARY.md 纯粹是 glossary**，不包含实现细节。不是 spec、不是 scratch pad、不是实现决策的仓库。
- **惰性创建文件**：没有东西要写就不创建。不预先建空目录。

## 依赖关系

- **依赖**：自身的 `ADR-FORMAT.md` 和 `GLOSSARY-FORMAT.md`（disclosed reference）
- **被依赖**：`grill-with-docs`、`triage`、`improve-codebase-architecture`、`wayfinder` 都内部调用它；多个 skill（tdd、diagnosing-bugs、to-tickets、triage 等）都会读它产出的 `GLOSSARY.md`
- **独立可用**：是。拷出去就能用。

## 关键洞察

1. **它是整个体系的"领域记忆"的维护者**。`GLOSSARY.md` 是所有 skill 共享的 glossary，`docs/adr/` 是所有 skill 共享的决策记录。`domain-modeling` 是唯一有权限写它们的 skill。
2. **ADR 的三个条件是一个精心设计的过滤器**。大多数"决定"不满足这三个条件——它们不需要 ADR。这个过滤器防止 ADR 目录变成垃圾场。
3. **"challenge against the glossary"是最有攻击性的操作**——它不是被动记录，而是主动对抗术语漂移。用户随口说了一个词，agent 会说"你的 glossary 里不是这样定义的"。
