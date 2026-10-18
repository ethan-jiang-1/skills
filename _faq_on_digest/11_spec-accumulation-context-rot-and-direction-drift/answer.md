# spec 和决定越堆越多时，context 腐化与方向漂移有没有机理上的预防？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [Artifact Boundary](../../_digest/patterns/artifact-boundaries.md)

本文只处理机制与用法。安装面的常驻成本见 [02](../02_will-too-many-skills-overload-context/answer.md)：02 管"装了多少 skill 会占多少 context"，本篇管"工作过程中累积的 spec、决定和交接件怎样不烂掉"。结论以当前同步到的上游状态（v1.3.1）为准；技能会继续演进，行为以各 `SKILL.md` 为准。

## 直接回答

有，而且不是"顺手写文档"，是**分开对付两种腐烂**的两套机制；两套都靠**写入时节流 + 在边界上重置**，不靠"定期回头大扫除"：

1. **context 腐化**（窗口里堆了过期、重复、无关的东西）→ session 生命周期纪律：把 context 当工作内存，在 phase 边界上决定继续、清空、交接、脱手还是压缩。
2. **artifact 腐化**（spec、ticket、handoff、steering 文件越写越多、越写越旧）→ 粒度契约加 single source of truth：重点在**规定不写什么**。
3. **方向漂移**（术语、决定、范围各自往前走）→ `GLOSSARY.md` 的当场对质、ADR 的 supersede 语义，以及 `.out-of-scope/` 这个否决档案。
4. **harness 自身**（`AGENTS.md`、标准文件、自动化检查）→ `/retro`：机械错误降级成确定性检查，判断题才写进标准。

![四种腐烂、四个对策，以及一个没有主人的格子](figures/four-decays.svg)

**它没有覆盖的一格**：没有任何 skill 负责回头审计**已经发出去的 spec 和 ticket** 是否过时或互相矛盾。`superseded by` 这套状态语义只给了 ADR 和学习记录，spec 和 ticket 没有对应字段；方向被重画时，"哪份 spec 还算数"在工具链里没有 owner。这一格是实测出来的，做法见[没有主人的那一格](./the-gap.md)。

一句话版本：**这套体系把防腐放在"每写一条就少写一条会烂的东西"和"每个 session 边界重置一次"上，所以它防得住累积，防不住回头对账。**

## 四种腐烂，四个对策

| 腐烂 | 机制与所有者 | 对策 |
| --- | --- | --- |
| context 腐化 | session 生命周期（`ask-matt` 的 context hygiene） | 边界重置：继续 / 清空 / 交接 / 子代理 / 压缩 |
| artifact 腐化 | 单一来源 + 粒度契约（`writing-for-agents`） | 规定「不写什么」：路径、代码片段、环境的复述 |
| 方向漂移 | `GLOSSARY` / ADR / 否决档案 | supersede 语义；冲突当场对质；被否方向归档 |
| harness 自身 | `/retro` | 机械转确定性检查；常驻文件只留导航指针 |
| **已发出的 spec / ticket** | **没有任何 skill 负责** | **要你自己补一个动作和一个 owner** |

前四条在[机制详解](./mechanisms.md)里逐条落到源码；最后一条在[没有主人的那一格](./the-gap.md)里给实测证据和补法。

## 这套回答怎么读

| 你想拿到什么 | 读哪一页 |
| --- | --- |
| 四个机制分别怎么运作，每条规则的原文和行号在哪 | [机制详解](./mechanisms.md) |
| 这套体系没覆盖的一格，以及你要自己补的动作 | [没有主人的那一格](./the-gap.md) |
| 明天就能照做的动作清单，每条防的是什么 | [用法清单](./playbook.md) |

## 结论的边界

分清两类材料，免得把解读当成上游承诺：

- **当前行为**以上游源码为准：`skills/**/SKILL.md`。本页所有结论都指向具体文件与行号。
- **`_digest/`、`_faq_on_digest/` 与 `_handbook_*` 是本仓库（这个 fork）的解读层**，不在上游仓库里。解读与源码冲突时，应修正解读。
- **命令名沿用本仓库与 `ask-matt` 的写法**（`/clear`、`/compact`、`/handoff` 等）。这套规则讲的是动作本身，不同 harness 的等价物可能叫别的名字，也可能由别的机制提供；不要因为名字对不上就以为规则不适用。
- 缺口那一页里，**实测部分**（检索结果、文件位置）是事实，**"你要自己补的动作"是延伸**，两者分开标注。

## 继续阅读

- 技能源文件（当前行为）：[ask-matt 的 context hygiene 与 phase boundaries](../../skills/engineering/ask-matt/SKILL.md)、[PHASE-BOUNDARIES 决策树](../../skills/engineering/ask-matt/PHASE-BOUNDARIES.md)、[writing-for-agents 的 pruning 纪律](../../skills/productivity/writing-for-agents/SKILL.md)、[domain-modeling](../../skills/engineering/domain-modeling/SKILL.md)、[wayfinder](../../skills/engineering/wayfinder/SKILL.md)、[retro](../../skills/engineering/retro/SKILL.md)
- 系统背景：[Artifact Boundary 模式](../../_digest/patterns/artifact-boundaries.md)、[Decision Gate 模式](../../_digest/patterns/decision-gates.md)、[设计哲学（失败模式清单）](../../_digest/system/design-philosophy.md)
- 相邻问题：[02：装很多 skill 会不会挤占 context](../02_will-too-many-skills-overload-context/answer.md)（常驻成本，与本篇的累积成本相对）、[05：完整工程工作流](../05_comprehensive-install-for-serious-engineers/answer.md)、[09：需求工程](../09_skills-for-requirements-engineering-of-agent-apps/answer.md)、[10：验收与质量](../10_skills-for-accepting-and-evaluating-ai-built-software/answer.md)
