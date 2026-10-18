# 用法清单：九个动作，各自防的是什么

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [机制详解](./mechanisms.md)

这一页只放动作，按工作发生的顺序排列。每条给三件事：**什么时候做**、**做什么**、**防的是什么**。依据一律在源码里，链接给到具体行。

## 澄清阶段：还没写任何 artifact

**1. 用 `/grill-with-docs`，不用 `/grill-me`。**
只要人在一个有仓库的工作目录里，两者跑的是同一场访谈，但前者把结论留在 `GLOSSARY.md` 和 ADR 里。 [`ask-matt`:17](../../skills/engineering/ask-matt/SKILL.md#L17) 的原话是它"strictly the better one"。
**防的是**：澄清完什么都不剩，下个 session 从零再问一遍。

**2. 想不清楚的东西留在 Not yet specified，不硬塞成 ticket。**
`wayfinder` 的判据是"你现在能不能精确表述这个问题"，**不是**"你现在能不能回答它"（[`wayfinder`:88](../../skills/engineering/wayfinder/SKILL.md#L88)）。
**防的是**：制造一批注定要重写的 artifact，也就是你说的"spec 越堆越多"的主要来源。

**3. 大范围摇摆：map 清了走 `/to-spec`，不直接 `/implement`。**
[`ask-matt`:52](../../skills/engineering/ask-matt/SKILL.md#L52) 说跳过那一步 collapse 会 "throws the linked detail away"：地图的价值在决策之间的链接，直接开工等于把它们丢掉。
**防的是**：决策链在开工时断掉，实现阶段重新猜一遍已经决定过的事。

## 写入 artifact 时

**4. spec 与 ticket 不写文件路径，也不写代码片段。**
[`to-spec`:55](../../skills/engineering/to-spec/SKILL.md#L55) 给的理由是"may end up being outdated very quickly"；[`to-tickets`:105](../../skills/engineering/to-tickets/SKILL.md#L105) 是"they go stale fast"。
**防的是**：artifact 写完就开始过期。这是最便宜的一条防腐措施，代价接近零。

**5. 方向变了，先改 `GLOSSARY.md` 或 ADR，再改代码。**
[`code-review` 的 Spec 轴](../../skills/engineering/code-review/SKILL.md#L9)是拿 diff 对 originating spec 判的；术语冲突则要在当场问清楚到底是哪个意思（[`domain-modeling`:46](../../skills/engineering/domain-modeling/SKILL.md#L46)）。
**防的是**：源头没改，审查继续拿旧标准判新代码，于是每一轮迭代都要重新吵一次同一个问题。

**6. 被否掉的方向要落盘：ADR 或 `.out-of-scope/`。**
带站得住的理由否掉方案时，记成 ADR，好让未来的架构审查"don't re-suggest it"（[`improve-codebase-architecture`:70](../../skills/engineering/improve-codebase-architecture/SKILL.md#L70)）；被拒的 enhancement 写进 `.out-of-scope/` 再关闭（[`triage`:85](../../skills/engineering/triage/SKILL.md#L85)）。
**防的是**：同一个方向被反复提出、反复否决。这是滚动迭代里最耗人的那部分。

## 切换 context 时

**7. spec 到 tickets 之间别清 context；ticket 到 implement 之间必须清。**
前者要 reasoning 原样保留（[`ask-matt`:36](../../skills/engineering/ask-matt/SKILL.md#L36)），后者因为 ticket 就是 context 的替代输入（[`:24`](../../skills/engineering/ask-matt/SKILL.md#L24)）。
**防的是**：两个方向的错都用同一个默认动作解决，要么丢掉推理，要么把上一张票的噪声带进下一张。

**8. 每个 phase 边界显式做一次五选一，别默认 `/compact`。**
顺序是：能继续吗 → 下一步用不到吗（`/clear`）→ 要带走吗（`/handoff`）→ 能脱手吗（子代理）→ 否则 `/compact`（[PHASE-BOUNDARIES.md:19–40](../../skills/engineering/ask-matt/PHASE-BOUNDARIES.md#L19-L40)）。
**防的是**：mid-phase 压缩导致"新 session 对某个被摘要压平的决定了如指掌地判错"（[同文件 `:40`](../../skills/engineering/ask-matt/PHASE-BOUNDARIES.md#L40)）。

## 收尾

**9. 跑 `/retro`，重点清 steering 文件。**
机械规则一律变成确定性检查（[`retro`:19](../../skills/engineering/retro/SKILL.md#L19)），`AGENTS.md` 只留 navigation pointer（[`:41`](../../skills/engineering/retro/SKILL.md#L41)），专门找占 context 不改行为的 no-op（[`:22`](../../skills/engineering/retro/SKILL.md#L22)）。要在被复盘的 session 里跑，clear 之前。
**防的是**：环境本身慢慢变脏，而那是最难被察觉的一层腐化，因为它影响每一次运行。

## 按症状查动作

| 你的症状 | 做哪几条 |
| --- | --- |
| 一个 session 里越聊越乱，模型开始重复问已经答过的事 | 7、8 |
| spec 写完没人看，实现的时候各做各的 | 4、5 |
| 同一个术语在代码、issue、对话里是三个意思 | 5 |
| 讨论里出现"这个我们不是早就否过了吗"，但没人指出否在哪 | 6 |
| 大功能还在迷雾里，却已经开始拆 ticket | 2、3 |
| 模型反复给过时方案，review 抓不到重点 | 9 |
| 项目在多个迭代里反复换方向，旧 spec 还开着 | 5、6，再加[缺口](./the-gap.md)里的补法 |

## 不要做的事

- **不要把还没想清的东西写成 ticket。** 它不会让问题变清楚，只会让 tracker 变长。
- **不要在 spec 和 ticket 里写文件路径与代码片段。** 例外只有一个：原型产出的片段比散文更精确地编码了决定（状态机、reducer、schema），可以内联并注明来源。
- **不要默认 `/compact`，也不要在 mid-phase compact。** 它是树的最底层，不是第一反应。
- **不要在来源没更新时先改代码。** 先动 `GLOSSARY.md` / ADR / spec，再动实现。
- **不要让已经不算数的 spec 沉默地留在 tracker 里。** 这一条上游没有对应机制，见[没有主人的那一格](./the-gap.md)。

## 继续阅读

- [主回答](./answer.md)：三个位置、一个横切、一个缺口，以及总图
- [机制详解](./mechanisms.md)：每条动作背后的规则原文
- [没有主人的那一格](./the-gap.md)：这套体系没覆盖的地方
