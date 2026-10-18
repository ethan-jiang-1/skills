# Artifact Boundary 模式

## 是什么

Matt 把 conversation context 当作有限的 **working memory**，把 spec、ticket、ADR、`GLOSSARY.md`、research note 等当作可跨 session 和 agent 的 **durable interface**。这不是“顺手写文档”：每次 context 需要被清空、分叉或并行时，先把下一步真正需要的知识压缩成一个可以定位的 artifact。

`ask-matt` 要求从 grilling 到 `to-tickets` 保持同一个 context window；ticket 生成后，每个 `/implement` 则从 fresh context 开始。这里的 ticket 不只是待办项，而是 context 的替代输入。 [来源：`ask-matt`](../../skills/engineering/ask-matt/SKILL.md#L34-L38)

![上下文如何穿过 artifact boundary](./figures/artifact-boundaries.svg)

## Artifact 也有职责分层

| Artifact | 保存什么 | 刻意不保存什么 |
|---|---|---|
| `GLOSSARY.md` | 统一术语 | 实现细节、临时推理 |
| ADR | 难以逆转且需要解释取舍的决策 | 一般性、易逆转的讨论 |
| spec | 用户视角的目标、测试与实现决策 | 易过期的文件路径和完整 demo |
| ticket | 一个 fresh context 能完成的可验证 vertical slice 与 blocker | 整个项目的上下文 |
| wayfinder map | 低分辨率索引、目的地、未成形的 fog | 每个决定的完整正文 |
| handoff | 下一 session 的最小导览和已有 artifact 的 pointer | 对已有资料的复制 |

这些不是后来的总结，而是源文件直接给每种 artifact 规定的边界：`GLOSSARY.md` 只能是 glossary；spec/ticket 不写容易过期的文件路径；wayfinder map 是 index 而不是 store；handoff 应引用已有 artifact 而非复制。 [来源：`domain-modeling`](../../skills/engineering/domain-modeling/SKILL.md#L64) [来源：`domain-modeling`（ADR 三条件）](../../skills/engineering/domain-modeling/SKILL.md#L68-L74) [来源：`to-spec`](../../skills/engineering/to-spec/SKILL.md#L43-L57) [来源：`wayfinder`](../../skills/engineering/wayfinder/SKILL.md#L19-L25) [来源：`handoff`](../../skills/productivity/handoff/SKILL.md#L8-L16)

## 两个关键规则

### 1. Detail 有唯一 owner，其他地方只放 pointer

wayfinder 的 map 只保留“一行 gist + 指向已关闭 ticket 的链接”；决定完整内容只存在于那个 ticket。这样低分辨率地图可以每 session 加载，而需要时再 zoom 到具体 ticket。 [来源：`wayfinder`](../../skills/engineering/wayfinder/SKILL.md#L21-L23) [来源：`wayfinder`](../../skills/engineering/wayfinder/SKILL.md#L27-L71)

这比“把所有已知信息复制到新 prompt”更可靠：更新只有一个位置，读取成本也和当前问题的粒度匹配。

### 2. Artifact 的粒度必须匹配下一个消费者

`to-tickets` 要求每个 tracer-bullet ticket 能在单个 fresh context 中完成、独立 demo 或验证；`prototype` 则把可执行证据放在 throwaway branch，只把“它回答了什么”和指向该分支的 context pointer 带回 implementation issue。 [来源：`to-tickets`](../../skills/engineering/to-tickets/SKILL.md#L25-L40) [来源：`prototype`](../../skills/engineering/prototype/SKILL.md#L19-L26)

换句话说，artifact 不是越完整越好，而是要让下游不用猜、不用重建不相关的上游推理。

## 这如何影响 skill 的组织

写一个跨 session 或可并行的 skill 时，要先设计四件事：

1. **Authoritative artifact**：哪个文件、issue 或 comment 拥有完整事实？
2. **Consumer contract**：下一个 session/agent 最少要读什么才能继续？
3. **Pointer format**：摘要如何链接到正文，而不制造第二份事实？
4. **Context reset point**：在哪个 artifact 已经足够稳定后可以 handoff、clear context 或并行？

如果只能说“让下一个 agent 看聊天记录”，还没有形成 artifact boundary；如果每个 ticket 都塞入完整的 spec、代码路径和历史讨论，则 boundary 被重复内容重新抹平。

## 与 progressive disclosure 的关系

[Disclosed Reference](disclosed-reference.md) 是一个 skill 内的按需加载；artifact boundary 则是 skill **之间、session 之间和 agent 之间**的按需加载。两者都靠 context pointer，但前者管理 reference 的可见性，后者管理工作状态的所有权和交接。
