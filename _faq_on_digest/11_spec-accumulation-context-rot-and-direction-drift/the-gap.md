# 没有主人的那一格：已经发出的 spec 谁宣布作废

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [机制详解](./mechanisms.md)

这一页是整套回答里唯一一处**不是从源码读出来的结论**，而是实测出来的空白。所以先把三类内容分开：

- **实测部分**（下面的五条、检索命令、文件位置）是可复现的事实。
- **对比部分**（代码与环境有回头对账，spec 语料没有）同样是事实，指向具体文件和行号。
- **"你要自己补的动作"是延伸**，从这套体系已有的写法推出来，上游没有明写。

![护栏全在写入时；代码和环境有对账，spec 语料没有](figures/the-gap.svg)

## 实测：五条

1. **没有任何 skill 定期回头审计已发布的 spec / ticket。** 在 `skills/` 范围内检索这些词：

   ```bash
   grep -rniE "\baudit|\bprune|archive|sweep|housekeep|garbage collect|entropy" --include=*.md skills/
   ```

   唯一命中是 [`teach/RESOURCES-FORMAT.md`:31](../../skills/productivity/teach/RESOURCES-FORMAT.md#L31)，讲的是学习资源的 prune，与 spec 无关。

2. **supersede 语义没有给 spec。** 检索 `superseded` 只有三处命中：[`domain-modeling/ADR-FORMAT.md`:21](../../skills/engineering/domain-modeling/ADR-FORMAT.md#L21)（ADR）与 [`teach/LEARNING-RECORD-FORMAT.md`](../../skills/productivity/teach/LEARNING-RECORD-FORMAT.md#L21) 的两处（learning record）。**两种 artifact 有作废状态，spec 和 ticket 没有。**

3. **ticket 发布后不回写 spec。** [`to-tickets/SKILL.md`:67](../../skills/engineering/to-tickets/SKILL.md#L67) 明写 "Do NOT close or modify any parent issue"。上游后来把 ticket 改成挂成 parent 的 sub-issue，但那一行原文没变：**新增的是链接，不是状态回写**。

4. **spec 没有修改流程。** [`to-spec/SKILL.md`:7](../../skills/engineering/to-spec/SKILL.md#L7) 的定义是"不面试，只综合已经讨论过的内容"。方向变了，标准做法是重新讨论、重新编译一份 spec，而不是就地修旧的那份。

5. **过期的 spec 在工具链里是隐形的。** [`to-spec`:19](../../skills/engineering/to-spec/SKILL.md#L19) 发布 spec 时直接打 `ready-for-agent` 标签；而 [`triage` 的三个待办桶](../../skills/engineering/triage/SKILL.md#L58-L62)是"未标注 / `needs-triage` / `needs-info` 且有回复"，三桶都不包含它。更明确的是 [`ask-matt`:46](../../skills/engineering/ask-matt/SKILL.md#L46)：`/to-tickets` 产出的 ticket 天生 agent-ready，**不要拿去 triage**。所以一份过期的 spec 不会出现在任何例行视图里，只有人主动去看才会发现。

## 先回答一个反方意见：`code-review` 的 Spec 轴不算吗

不算，两者粒度不同。

[`code-review` 的 Spec 轴](../../skills/engineering/code-review/SKILL.md#L9)问的是"这份 diff 是否忠实实现了它的来源 spec"，每次改动跑一次。它**对账的是「本次改动 vs 它的那一份 spec」**，不是「tracker 里积压的 spec 之间」。方向重画之后，旧 spec 与旧 ticket 之间是否还互相矛盾、是否已经被新 spec 取代，没有任何一次例行的 Spec 轴会去问。

## 对比：别的对象都有回头对账

| 对象 | 回头对账 | 依据 |
| --- | --- | --- |
| 代码库 | 有。`/improve-codebase-architecture`"随时有空就跑一次"，扫描 deepening 机会 | [`ask-matt`:58](../../skills/engineering/ask-matt/SKILL.md#L58) |
| agent 环境 | 有。`/retro` 在构建之后回看这次 session，把摩擦变成检查与标准 | [`ask-matt`:32](../../skills/engineering/ask-matt/SKILL.md#L32)、[`retro`](../../skills/engineering/retro/SKILL.md) |
| 领域语言 | 有，且是常驻的。术语一冲突就当场对质 | [`domain-modeling`:46](../../skills/engineering/domain-modeling/SKILL.md#L46) |
| **spec 与 ticket 语料** | **没有** | 上面实测第 1、5 条 |

所以这一格的特殊性不在于"这套体系不做对账"，而在于**同类对象里只有它没有**。

## 为什么会长成这个形状（这一节是我的读法，不是源码结论）

上游没有任何地方解释过原因，所以下面是我的推断，请按推断读：

写入时的闸门便宜、可局部执行、当场见效：ADR 三条件、glossary 只是 glossary、ticket 不写路径，都是"写的时候顺手少写一点"。回头对账要贵得多，它需要跨 session 的全局视野、一个有权宣布作废的 owner，以及一套 spec 状态机。对一个刻意保持"小、可组合、单一来源"的 skill 集合来说，这三样东西都不好找地方放。

如果这个推断成立，缺口的形状就是可预期的：**闸门建在了每个写入点上，而对账需要一个没有对应 skill 的位置。**

## 你要自己补的动作

因为 spec 没有 supersede 字段、也没有 owner，方向重画时你得手动承担这件事。两个做法都成立，照你已经在用的 artifact 惯例挑一个：

**做法 A：借 ADR 的写法，在旧 spec 上标掉作废。** 照 [`ADR-FORMAT.md`:21](../../skills/engineering/domain-modeling/ADR-FORMAT.md#L21) 的 Status 语义，在 spec 顶部（或在 tracker 上）加一行状态与原因，指回接替它的新 spec。适合"方向没全变，只是某部分被新决定覆盖"的情况。

**做法 B：按 wayfinder 的立场，把重画当新 effort 的开端。** 照 [`wayfinder/SKILL.md`:99](../../skills/engineering/wayfinder/SKILL.md#L99) 的原文 "a fresh effort, not a resumption"：明确关闭旧 spec 与 tickets，不假装续做。适合"destination 本身变了"的情况。

**关键不是选哪种，而是让它有一个明确的动作和人。** 两种做法的共同点是把"这份已经不算数了"从口头共识变成一个可以被下一个 agent 读到的信号。缺了这一步，过期的 spec 会静默地留在 tracker 里，成为下一次漂移的输入：新 session 读它、按它实现，然后在 code review 的 Spec 轴上和当前方向打架。

## 怎么知道自己已经踩到这一格

四个信号，出现任意一个就该动手：

1. 同一个功能在 tracker 上有两份或更多 spec，都没写状态。
2. code review 的 Spec 轴常常在争论"要按哪份 spec 判"。
3. 有人说"这个我们不是早就否了吗"，但没人能指出否在哪里（说明它进的是聊天，不是 `.out-of-scope/`）。
4. `/wayfinder` 的 destination 改过，但旧 map 的 tickets 还开着。

前三个对应做法 A，第四个对应做法 B。

## 继续阅读

- [机制详解](./mechanisms.md)：为什么防腐落在写入时与边界，以及这套体系其实有回头对账
- [用法清单](./playbook.md)：九个动作，含"被否方向落盘"的具体做法
- 技能源文件：[to-spec](../../skills/engineering/to-spec/SKILL.md)、[to-tickets](../../skills/engineering/to-tickets/SKILL.md)、[wayfinder](../../skills/engineering/wayfinder/SKILL.md)、[triage](../../skills/engineering/triage/SKILL.md)、[ADR-FORMAT](../../skills/engineering/domain-modeling/ADR-FORMAT.md)、[OUT-OF-SCOPE](../../skills/engineering/triage/OUT-OF-SCOPE.md)
