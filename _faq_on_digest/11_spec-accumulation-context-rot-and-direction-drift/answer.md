# spec 和决定越堆越多时，context 腐化与方向漂移有没有机理上的预防？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [Artifact Boundary](../../_digest/patterns/artifact-boundaries.md)

本文只处理机制与用法。安装面的常驻成本见 [02](../02_will-too-many-skills-overload-context/answer.md)：02 管"装了多少 skill 会占多少 context"，本篇管"工作过程中累积的 spec、决定和交接件怎样不烂掉"。

## 直接回答

有，而且是分层的：**三个位置各有防腐机制，漂移是横切的一层**。所有机制都靠**写入时节流 + 在边界上重置**，不靠"定期回头大扫除"。

**三个位置：**

1. **会话窗口**（过期、重复、无关的东西堆在 context 里）→ session 生命周期纪律：把 context 当工作内存，在 phase 边界上决定继续、清空、交接、脱手还是压缩。
2. **持久 artifact**（spec、ticket、handoff 越写越多、越写越旧）→ 粒度契约加 single source of truth：重点在**规定不写什么**。
3. **agent 环境**（`AGENTS.md`、标准文件、自动化检查）→ `/retro`：机械错误降级成确定性检查，判断题才写进标准。

**一个横切：漂移。** 术语、决定、范围、目标会各自随时间分叉，对应四种出口：`GLOSSARY.md` 当场对质、ADR 的 supersede 语义、`.out-of-scope/` 否决档案、`wayfinder` 的 destination 重画。

![三个位置各有对策，横切的漂移漏了一格](figures/four-decays.svg)

**缺的一格：** 代码有定期对账（`/improve-codebase-architecture`，[`ask-matt`:58](../../skills/engineering/ask-matt/SKILL.md#L58) 说的是"随时有空就跑一次"），环境也有定期对账（`/retro`），但**已经发出去的 spec 和 ticket 没有**：没有任何 skill 回头审计它们是否过时或互相矛盾，而 `superseded by` 这套状态语义只给了 ADR 和学习记录。方向被重画时，"哪份 spec 还算数"在工具链里没有 owner。这一格是实测出来的，做法见[没有主人的那一格](./the-gap.md)。

一句话版本：**它防得住累积，防不住已经积累出来的东西之间互相对账。**

## 三个位置，一个横切，一个缺口

| 层 | 谁负责 | 对策 |
| --- | --- | --- |
| 会话窗口 | session 生命周期（`ask-matt` 的 context hygiene） | 边界重置：继续 / 清空 / 交接 / 子代理 / 压缩 |
| 持久 artifact | 单一来源 + 粒度契约（`writing-for-agents`） | 规定「不写什么」：路径、代码片段、环境的复述 |
| agent 环境 | `/retro` | 机械转确定性检查；常驻文件只留导航指针 |
| **横切：漂移** | `GLOSSARY` / ADR / `.out-of-scope/` / `wayfinder` | supersede 语义；冲突当场对质；被否方向归档；destination 重画就另起一次 |
| **缺的一格：spec 与 ticket 的漂移** | **没有任何 skill 负责回头对账** | **要你自己补一个动作和一个 owner** |

前三条在[机制详解](./mechanisms.md)里逐条落到源码；最后一条在[没有主人的那一格](./the-gap.md)里给实测证据和补法。

## 这套回答怎么读

| 你想拿到什么 | 读哪一页 |
| --- | --- |
| 四个机制（三个位置加一个横切）分别怎么运作，每条规则的原文和行号在哪 | [机制详解](./mechanisms.md) |
| 这套体系没覆盖的一格，以及你要自己补的动作 | [没有主人的那一格](./the-gap.md) |
| 明天就能照做的动作清单，每条防的是什么 | [用法清单](./playbook.md) |

## 结论的边界

分清两类材料，免得把解读当成上游承诺：

- **当前行为**以上游源码为准：`skills/**/SKILL.md`。本页所有结论都指向具体文件与行号。
- **`_digest/`、`_faq_on_digest/` 与 `_handbook_*` 是本仓库（这个 fork）的解读层**，不在上游仓库里。解读与源码冲突时，应修正解读。
- **命令名沿用本仓库与 `ask-matt` 的写法**（`/clear`、`/compact`、`/handoff` 等）。这套规则讲的是动作本身，不同 harness 的等价物可能叫别的名字，也可能由别的机制提供；不要因为名字对不上就以为规则不适用。
- 缺口那一页里，**实测部分**（检索结果、文件位置）是事实，**"你要自己补的动作"是延伸**，两者分开标注。

### 本文读的是哪个快照，上游后来动了什么

行号指向本地 checkout 的 **v1.3.1 快照**（`skills/**` 在 `main` 的 `24fe0ef`）。**`upstream/main` 此后已前进 46 个 commit、80 个文件**，其中四个文件是本文大量引用的。逐条核对后的结论是：**四条机制与缺口判断都不受影响**。

| 文件 | 上游改了什么 | 对本文的影响 |
| --- | --- | --- |
| [`to-tickets`](../../skills/engineering/to-tickets/SKILL.md) | ticket 现在挂成 parent issue 的 sub-issue | 无。**"Do NOT close or modify any parent issue" 原文未变**，仍然没有回写 spec 的状态 |
| [`wayfinder`](../../skills/engineering/wayfinder/SKILL.md) | ticket 不再带 triage 标签；research 分支只推不 PR；交叉引用要写真实 id | 无。destination、作废、出范围三条规则一字未动 |
| [`code-review`](../../skills/engineering/code-review/SKILL.md) | 标准文件改为全仓搜索；两个 sub-agent 改为前台同时发起 | 无。Spec 轴的定义（拿 diff 对 originating spec）未变 |
| [`ask-matt`](../../skills/engineering/ask-matt/SKILL.md) | 新增一条：说明某个 skill 做什么之前，先读它的 `SKILL.md` | 加强本文的做法。路由摘要只作导航，不作权威 |

另外上游新增了 [`SCOPE.md`](https://github.com/mattpocock/skills/blob/main/SCOPE.md)（仓库级的收录门槛）与 6 条 `.out-of-scope/` 记录：**机制四的"范围档"在上游被进一步制度化**，`.out-of-scope/` 现在有索引页，且要求在提 issue 前先读一遍。这属于同类机制的加强，不是新机制。（`SCOPE.md` 与那 6 条记录目前只在上游，本地 checkout 还没有。）

要按最新上游使用，走 [06 的更新流程](../06_how-to-update-global-and-project-skills/answer.md)；同步后行号会变，结论不变。

## 继续阅读

- 技能源文件（当前行为）：[ask-matt 的 context hygiene 与 phase boundaries](../../skills/engineering/ask-matt/SKILL.md)、[PHASE-BOUNDARIES 决策树](../../skills/engineering/ask-matt/PHASE-BOUNDARIES.md)、[writing-for-agents 的 pruning 纪律](../../skills/productivity/writing-for-agents/SKILL.md)、[domain-modeling](../../skills/engineering/domain-modeling/SKILL.md)、[wayfinder](../../skills/engineering/wayfinder/SKILL.md)、[retro](../../skills/engineering/retro/SKILL.md)
- 系统背景：[Artifact Boundary 模式](../../_digest/patterns/artifact-boundaries.md)、[Decision Gate 模式](../../_digest/patterns/decision-gates.md)、[设计哲学（失败模式清单）](../../_digest/system/design-philosophy.md)
- 相邻问题：[02：装很多 skill 会不会挤占 context](../02_will-too-many-skills-overload-context/answer.md)（常驻成本，与本篇的累积成本相对）、[05：完整工程工作流](../05_comprehensive-install-for-serious-engineers/answer.md)、[09：需求工程](../09_skills-for-requirements-engineering-of-agent-apps/answer.md)、[10：验收与质量](../10_skills-for-accepting-and-evaluating-ai-built-software/answer.md)
