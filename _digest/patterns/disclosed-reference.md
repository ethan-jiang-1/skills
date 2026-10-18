# Disclosed Reference 模式

## 是什么

Skill 的核心内容在 `SKILL.md` 里，但辅助内容推到同目录的其他文件中，只在需要时才通过 **context pointer**（一句话引用）加载。

## 和 thin-wrapper 的区别

- **Thin wrapper**：一个 skill 委托给另一个 skill（跨目录调用）
- **Disclosed reference**：一个 skill 内部引用自己的辅助文件（同目录内，不跨 skill）

两者都是 progressive disclosure——把不需要时刻可见的内容推到视线之外。

## 典型实例

| Skill | Reference 文件 | 什么时候加载 |
|---|---|---|
| `writing-for-agents` | `SKILL-MECHANICS.md` | 写或编辑 skill 时需要 frontmatter、invocation 和 router 规范 |
| `codebase-design` | `DEEPENING.md`, `DESIGN-IT-TWICE.md` | 需要 deepening 方法论或设计探索时 |
| `prototype` | `LOGIC.md`, `UI.md` | 判断问题类型后加载对应分支 |
| `tdd` | `tests.md`, `mocking.md` | 需要测试示例或 mock 指南时 |
| `triage` | `AGENT-BRIEF.md`, `OUT-OF-SCOPE.md` | 写 agent brief 或处理 `.out-of-scope/` 时 |
| `domain-modeling` | `ADR-FORMAT.md`, `GLOSSARY-FORMAT.md` | 写 ADR 或更新 GLOSSARY.md 时 |
| `teach` | 3 个 FORMAT 文件（`MISSION-FORMAT.md`、`RESOURCES-FORMAT.md`、`LEARNING-RECORD-FORMAT.md`；目录里另有 `GLOSSARY-FORMAT.md`，但当前没有 pointer） | 写对应文档时 |
| `setup-matt-pocock-skills` | 5 个 seed template | 选择对应 tracker 类型后 |

## 什么时候用

- `SKILL.md` 太长，大部分内容只在特定分支需要 → 推出去
- 内容是**格式规范**或**示例**（不是每次都要看） → 推出去
- 内容是**分叉逻辑**（如 `prototype` 的两个分支） → 推出去
- 反之，如果内容在**每个分支**都需要 → 留在 `SKILL.md` 里

## Context pointer 的写法

不是 "see `GLOSSARY.md` for details"——太弱，模型可能忽略。而是把 pointer 和触发条件绑定：

```
- **"Does this logic / state model feel right?"** → [LOGIC.md](LOGIC.md). Build a single shareable HTML file (free-play buttons plus tabbed guided walkthroughs) that pushes the state machine through cases that are hard to reason about on paper, and that a non-developer can drive.
```

```
- **"What should this look like?"** → [UI.md](UI.md). Generate several radically different UI variations on a single route, switchable via a URL search param and a floating bottom bar.
```

（两条均逐字引自 `prototype/SKILL.md` 的 reference 指针。）

好的 context pointer 告诉模型**什么时候**去读、**读什么**、**为什么要读**。

## 关键洞察

1. **Disclosed reference 和 external reference 的边界是 skill 系统**。当前 skill 目录内的 sibling file 是 disclosed（仍属于这个 skill）；skill 系统外、没有 description 且不可调用的普通文件才是 external。其他 skill 拥有的文件不应被当作共享 external reference，跨 skill 复用应通过调用名表达。
2. **这个模式让 skill 目录成为自包含的发布单元**。你拷走整个目录，所有 reference 文件都跟在一起——不需要跨目录找依赖。
3. **context pointer 的质量直接决定了 disclosed reference 是否能被触达**。pointer 太弱 → 模型永远不去读 → disclosed reference 形同虚设。pointer 太强 → 每次都被读 → 失去了 progressive disclosure 的意义。
