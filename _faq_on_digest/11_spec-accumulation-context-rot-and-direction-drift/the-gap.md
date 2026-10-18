# 没有主人的那一格：已经发出的 spec 谁宣布作废

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [机制详解](./mechanisms.md)

这一页是整套回答里唯一一处**不是从源码读出来的结论**，而是实测出来的空白。所以先把两类内容分开：

- **实测部分**（下面的四条、检索命令、文件位置）是可复现的事实，以 v1.3.1 的 `skills/` 范围为准。
- **"你要自己补的动作"是延伸**，从这套体系已有的写法推出来，但上游没有明写。

![护栏全在写入时，事后对账是空的](figures/the-gap.svg)

## 实测：四条

1. **没有任何 skill 定期回头审计已发布的 spec / ticket。** 在 `skills/` 范围内检索这些词：

   ```bash
   grep -rniE "\baudit|\bprune|archive|sweep|housekeep|garbage collect|entropy" --include=*.md skills/
   ```

   唯一命中是 [`teach/RESOURCES-FORMAT.md`:31](../../skills/productivity/teach/RESOURCES-FORMAT.md#L31)，讲的是学习资源的 prune，与 spec 无关。

2. **supersede 语义没有给 spec。** 检索 `superseded` 只有三处命中：[`domain-modeling/ADR-FORMAT.md`:21](../../skills/engineering/domain-modeling/ADR-FORMAT.md#L21)（ADR）与 [`teach/LEARNING-RECORD-FORMAT.md`](../../skills/productivity/teach/LEARNING-RECORD-FORMAT.md#L21) 的两处（learning record）。**两种 artifact 有作废状态，spec 和 ticket 没有。**

3. **ticket 发布后不回写 spec。** [`to-tickets/SKILL.md`:67](../../skills/engineering/to-tickets/SKILL.md#L67) 明写 "Do NOT close or modify any parent issue"。

4. **spec 没有修改流程。** [`to-spec/SKILL.md`:7](../../skills/engineering/to-spec/SKILL.md#L7) 的定义是"不面试，只综合已经讨论过的内容"。方向变了，标准做法是重新讨论、重新编译一份 spec，而不是就地修旧的那份。

## 为什么会长成这个形状

不是疏漏，是取向。整套体系的防腐资源都投在两个地方：

| 投入点 | 做法 | 覆盖的腐烂 |
| --- | --- | --- |
| **写入时** | ADR 三条件闸门、glossary 只能记术语、ticket 不写路径与片段、被否方向进 `.out-of-scope/` | 让会烂的东西从一开始就少 |
| **每个 session 边界** | phase boundary 五选一，每段 context 都有死亡时刻 | 让噪声不跨段累积 |

"周期性回头审计"是第三种投入点，它需要的东西正好是这套体系刻意不保留的：一份跨越多个 session 的全局视野、一个有权宣布作废的 owner、以及一套 spec 状态机。对一个"小、可组合、单一来源"的 skill 集合来说，加上这一层会引入它一直在避免的常驻成本。

所以缺口的形状是：**它防得住累积，防不住已经积累出来的东西之间互相矛盾。**

## 你要自己补的动作

因为 spec 没有 supersede 字段、也没有 owner，方向重画时你得手动承担这件事。两个做法都成立，照你已经在用的 artifact 惯例挑一个：

**做法 A：借 ADR 的写法，在旧 spec 上标掉作废。** 照 [`ADR-FORMAT.md`:21](../../skills/engineering/domain-modeling/ADR-FORMAT.md#L21) 的 Status 语义，在 spec 顶部（或在 tracker 上）加一行状态与原因，指回接替它的新 spec。适合"方向没全变，只是某部分被新决定覆盖"的情况。

**做法 B：按 wayfinder 的立场，把重画当新 effort 的开端。** 照 [`wayfinder/SKILL.md`:99](../../skills/engineering/wayfinder/SKILL.md#L99) 的原文 "a fresh effort, not a resumption"：明确关闭旧 spec 与 tickets，不假装续做。适合"destination 本身变了"的情况。

**关键不是选哪种，而是让它有一个明确的动作和人。** 两种做法的共同点是把"这份已经不算数了"从口头共识变成一个可以被下一个 agent 读到的信号。缺了这一步，过期的 spec 会静默地留在 tracker 里，成为下一次漂移的输入：新 session 读它、按它实现、然后在 code review 的 Spec 轴上和当前方向打架。

## 怎么知道自己已经踩到这一格

四个信号，出现任意一个就该动手：

1. 同一个功能在 tracker 上有两份或更多 spec，都没写状态。
2. code review 的 Spec 轴常常在争论"要按哪份 spec 判"。
3. 有人说"这个我们不是早就否了吗"，但没人能指出否在哪里（说明它进的是聊天，不是 `.out-of-scope/`）。
4. `/wayfinder` 的 destination 改过，但旧 map 的 tickets 还开着。

前三个对应做法 A，第四个对应做法 B。

## 继续阅读

- [机制详解](./mechanisms.md)：为什么防腐落在写入时与边界，而不落在对账
- [用法清单](./playbook.md)：九个动作，含"被否方向落盘"的具体做法
- 技能源文件：[to-spec](../../skills/engineering/to-spec/SKILL.md)、[to-tickets](../../skills/engineering/to-tickets/SKILL.md)、[wayfinder](../../skills/engineering/wayfinder/SKILL.md)、[ADR-FORMAT](../../skills/engineering/domain-modeling/ADR-FORMAT.md)、[OUT-OF-SCOPE](../../skills/engineering/triage/OUT-OF-SCOPE.md)
