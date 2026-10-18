# 四个机制分别怎么运作：从源码逐条读下来

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [没有主人的那一格](./the-gap.md)

这一页回答"为什么"。主回答把答案分成**三个位置（会话窗口 / 持久 artifact / agent 环境）加一个横切（漂移）**，这里把每一条摊回源码：规则原文、它在哪个文件、它防的是什么。四节按这个顺序排：机制一至机制三是三个位置，机制四是横切的漂移，可以只读你需要的那一节。

判断依据是上游源码 `skills/**/SKILL.md`，即本地 checkout 的 v1.3.1 快照。`upstream/main` 之后又前进了 46 个 commit，其中触及本文引用文件的四处改动已逐条核对，结论不受影响，明细见[主回答的"结论的边界"](./answer.md)。本仓库的解读层（`_digest/`、`_faq_on_digest/`）只是读法，与源码冲突时以源码为准。

## 机制一：context 是工作内存，重置点固定在 phase 边界

这套体系不把对话历史当知识库，而是当**有寿命的工作内存**。清理不是等它脏了再洗，而是把"选哪个动作"固定在一个明确的时刻。

![context 的生命周期：哪里必须连续，哪里必须重置](figures/context-lifecycle.svg)

- [`ask-matt/SKILL.md`:36](../../skills/engineering/ask-matt/SKILL.md#L36) 的标题就是 **Context hygiene**：步骤 1 到 3 保持在**一个不断裂的 context window** 里（`/to-tickets` 之前不要 compact 或 clear），让澄清、spec、tickets 建立在同一套思考上；每个 `/implement` 再从 fresh context 开始，因为 ticket 本身就是 context 的替代输入。
- [`ask-matt/SKILL.md`:24](../../skills/engineering/ask-matt/SKILL.md#L24) 要求每个 ticket 一个 `/implement`、**之间 `/clear`**，理由写得很直白："Each ticket is self-contained, so the last one's context is disposable."
- [`ask-matt/PHASE-BOUNDARIES.md`:5](../../skills/engineering/ask-matt/PHASE-BOUNDARIES.md#L5) 规定 phase 边界是**唯一**该做这个决定的地方；mid-phase compact 会让 agent 丢掉线索。
- [同文件 `:40`](../../skills/engineering/ask-matt/PHASE-BOUNDARIES.md#L40) 把 `/compact` 定成 default 但**不是第一反应**，因为上面四个问题都比它便宜或更精确。从它开始的典型失败是 "a fresh session that is confidently wrong about a decision the summary flattened"。
- [同文件:44–51](../../skills/engineering/ask-matt/PHASE-BOUNDARIES.md#L44-L51) 用一张表说明取舍：Continue 是 primary source，信息全、噪声多、余地小；`/compact` 与 `/handoff` 是 secondary source，有损、噪声少、余地大。

`ask-matt` 还用 **smart zone**（模型仍能清晰推理的窗口区间）表达这个上限；其中的参考数字随模型变化，不要当固定阈值用。规则本身是：逼近了不要在降级状态下硬推，到最近的 phase 边界处理。

**这一层为什么有效。** 腐化的成因是"有用的、没用的、过期的信息混在一起，且无法区分"。它不去做区分，而是让每一段 context 都有明确的死亡时刻：要么因为下一步用不到而被清空，要么因为要带走而被压成交接件。两者都发生在边界上，而不是随手发生。

## 机制二：artifact 靠"规定不写什么"防腐

[`writing-for-agents/SKILL.md`](../../skills/productivity/writing-for-agents/SKILL.md) 给三种文档腐烂起了名字，并各给对策：

| 失败模式 | 位置 | 对策 |
| --- | --- | --- |
| **Duplication**（同一含义出现在两处） | [`:78`](../../skills/productivity/writing-for-agents/SKILL.md#L78) | single source of truth：改行为是改一个地方 |
| **Cache**（文档复述环境自己就能查到的事实） | [`:79`](../../skills/productivity/writing-for-agents/SKILL.md#L79) | 把 `package.json` scripts、配置、目录结构这类查询留给环境，原文理由是 "where they cannot go stale" |
| **Sediment**（沉积层） | [`:80`](../../skills/productivity/writing-for-agents/SKILL.md#L80) | 逐行 relevance 检查加持续 pruning。原文对这个词的描述是 "stale layers that settle because adding feels safe and removing feels risky, until you must core down through them to find what is still live" |

比"写什么"更重要的是每个 artifact 的**"不写什么"**，因为最容易过期的内容被直接挡在门外：

| Artifact | 明确不写 | 位置 |
| --- | --- | --- |
| spec | 具体文件路径和代码片段："may end up being outdated very quickly" | [`to-spec/SKILL.md`:55](../../skills/engineering/to-spec/SKILL.md#L55) |
| ticket | 同上："they go stale fast"；且必须能装进一个 fresh context window | [`to-tickets/SKILL.md`:105](../../skills/engineering/to-tickets/SKILL.md#L105)、[`:33`](../../skills/engineering/to-tickets/SKILL.md#L33) |
| handoff | 不复制已有 artifact 的内容，只按路径或 URL 引用 | [`handoff/SKILL.md`:12](../../skills/productivity/handoff/SKILL.md#L12) |
| wayfinder map | 不存正文：map 是 index, not a store，一个决定只活在它自己的 ticket 里 | [`wayfinder/SKILL.md`:23](../../skills/engineering/wayfinder/SKILL.md#L23) |
| subagent 之间 | 主要靠 context pointer 通信，不重复已有信息 | [`implement-spec/SKILL.md`:15](../../skills/engineering/implement-spec/SKILL.md#L15) |
| `GLOSSARY.md` | 不含实现细节。原文："not a spec, a scratch pad, or a repository for implementation decisions" | [`domain-modeling/SKILL.md`:64](../../skills/engineering/domain-modeling/SKILL.md#L64) |

**这一层为什么有效。** 文档腐烂的主要来源不是写得不好，而是写进了本来就会变的东西。文件路径会变、代码片段会变、环境会变，而目标、取舍理由、被验证过的决定相对稳定。所以它的做法是：把易变的东西从 artifact 里赶出去，让 artifact 只剩下不易变的结论。粒度契约则是同一条思路的延伸：一个 ticket 的大小由"下一个 context 能不能独立消费"决定，不由"信息全不全"决定。

## 机制三：`/retro` 治理的是 agent 的环境

harness 层的治理对应 [`retro`](../../skills/engineering/retro/SKILL.md)，它是主流程末端最新补上的一环（v1.3.0/1.3.1 这一批从 in-progress 毕业，见 [`_change_log/0006`](../../_digest/_change_log/0006-graduate-implement-spec-pr-retro-glossary-rename.md)）。它的治理对象明写是 **agent 的 environment，不是这次的代码**：

| 机制 | 位置 | 要点 |
| --- | --- | --- |
| 机械与判断二分 | [`:19`](../../skills/engineering/retro/SKILL.md#L19) | 机械违规（固定语法模式、被禁 API、导入形状、文件位置规则）一律做成确定性检查，"Default to building the check over writing the rule"；`CODING_STANDARDS.md` 只留真正的判断题 |
| 找 no-op | [`:22`](../../skills/engineering/retro/SKILL.md#L22) | 专门找 steering 文件里"不改变 agent 行为"的指令：占 context 却不产生效果 |
| 常驻文件纪律 | [`:41`](../../skills/engineering/retro/SKILL.md#L41) | `CLAUDE.md`/`AGENTS.md` 会被推送给每一个在该仓库工作的 agent，所以"used **incredibly sparingly**, usually only for navigation pointers" |
| 把规则放在压力最小处 | [:31–35](../../skills/engineering/retro/SKILL.md#L31-L35) | 实现 agent 的 context pressure 最大、review agent 最小，所以标准应由 review agent 承担 |

同一个治理思路也出现在上游仓库自己的决策里。有人要求给 setup skill 加一个 verify 模式，用来检查 `docs/agents/*.md` 是否和 seed template 发生了漂移，Matt 拒绝并给出替代：[`.out-of-scope/setup-skill-verify-mode.md`](../../.out-of-scope/setup-skill-verify-mode.md) 的措辞是改用自然语言 scope 一次 verification pass，"don't rewrite anything, just check my existing files against the current seed templates and **report drift**"。**他拒绝的是"为漂移检查再造一个 skill"，不是拒绝检查漂移。**

## 机制四：方向漂移有正式的表达方式

这是最贴"项目左晃右晃"的一层。它分三档，越往下改起来越贵。

![方向漂移的三档处理，以及唯一一处正面换向](figures/drift-layers.svg)

**术语档：冲突当场对质。** [`domain-modeling/SKILL.md`:46](../../skills/engineering/domain-modeling/SKILL.md#L46) 要求术语和 glossary 冲突时立刻叫停："Your glossary defines 'cancellation' as X, but you seem to mean Y. **Which is it?**"；[`:58`](../../skills/engineering/domain-modeling/SKILL.md#L58) 要求用户口述和代码矛盾时也必须摆出来。这条是常驻规则：写进 [`setup-matt-pocock-skills/domain.md`:43](../../skills/engineering/setup-matt-pocock-skills/domain.md#L43) 与 [:47–51](../../skills/engineering/setup-matt-pocock-skills/domain.md#L47-L51)，所有探索代码库的 agent 都会读到，内容包括"不要漂移到 glossary 明确避免的同义词"和"与现有 ADR 冲突必须显式提出，而不是悄悄覆盖"。

**决定档：有显式的版本语义。** [`domain-modeling/ADR-FORMAT.md`:21](../../skills/engineering/domain-modeling/ADR-FORMAT.md#L21) 的 Status frontmatter 是 `proposed | accepted | deprecated | superseded by ADR-NNNN`。[`teach`](../../skills/productivity/teach/SKILL.md) 里同构：learning record 用 `superseded by LR-NNNN`，并说明理由 "The history of how understanding evolved is itself useful signal"（[`LEARNING-RECORD-FORMAT.md`:46](../../skills/productivity/teach/LEARNING-RECORD-FORMAT.md#L46)）。**这是"方向变了"在 artifact 上的正式表达法。**

同时有两道节流阀，防止这一档自己堆积：

- ADR **只在三个条件全中**时才提议：难以逆转、没有背景会让人困惑、是真实取舍的结果；缺一就跳过（[domain-modeling/SKILL.md:68–72](../../skills/engineering/domain-modeling/SKILL.md#L68-L72)）。
- ADR 是"不要再打一遍"的装置：[`improve-codebase-architecture/SKILL.md`:14](../../skills/engineering/improve-codebase-architecture/SKILL.md#L14) 说 ADR 记录的是 "decisions this command should **not re-litigate**"；[`:70`](../../skills/engineering/improve-codebase-architecture/SKILL.md#L70) 更直接：用户带着站得住的理由否掉一个方案时，提议记成 ADR，"so future architecture reviews **don't re-suggest it**"。[`:56`](../../skills/engineering/improve-codebase-architecture/SKILL.md#L56) 则要求 ADR 冲突只在摩擦真实到值得重开时才提，不列每一个理论上的违例。

**范围档：被否掉的方向有独立档案。** [triage/OUT-OF-SCOPE.md:1–10](../../skills/engineering/triage/OUT-OF-SCOPE.md#L1-L10) 写明 `.out-of-scope/` 的两个用途是 **institutional memory**（为什么被拒，别随 issue 关闭而丢失）和 **deduplication**（新请求命中旧否决时直接翻出旧结论，不重新吵一遍）。落地动作有两处：[`triage/SKILL.md`:70](../../skills/engineering/triage/SKILL.md#L70) 每次分诊先读一遍 `.out-of-scope/*.md` 找相似的历史否决；[`:85`](../../skills/engineering/triage/SKILL.md#L85) 被拒的 enhancement 写进档案再关闭。**这套机制在上游仓库自己就在跑**：根目录 `.out-of-scope/` 下每个文件都带一节 `## Prior requests`，列着当时的 issue 号。

**大范围换向：只有 `/wayfinder` 正面处理。** 三条规则合起来构成它的立场：

- out-of-scope 的工作**永不 graduate**："it returns only if the **destination is redrawn**, and then as a **fresh effort, not a resumption**"（[`wayfinder/SKILL.md`:99](../../skills/engineering/wayfinder/SKILL.md#L99)）。
- "If the decision invalidates other parts of the map, **update or delete those tickets**"（[`:126`](../../skills/engineering/wayfinder/SKILL.md#L126)）。
- fog 还是 ticket 的判据是"你现在能不能精确表述这个问题"，**不是**"你现在能不能回答它"（[`:88`](../../skills/engineering/wayfinder/SKILL.md#L88)）。想不清楚的东西留在 **Not yet specified**，不要硬塞成 ticket。

也就是说，它对"项目来回晃"的正式立场是：**destination 被重画等于旧努力作废、另起一次，而不是接着往前走。** 但注意，这个立场目前只写在 `wayfinder` 里。

**这一层为什么是这个形状。** 漂移本身不是错误，敏捷迭代里换方向是正常的。这套体系不试图阻止它，而是要求每次漂移都在某个 artifact 上留下痕迹：术语改了改 glossary，决定改了改 ADR，范围改了进 out-of-scope，目标重画就关掉旧的。痕迹的作用不是记录历史，而是**让下一次讨论不用从零开始**。

## 三个位置和一个横切怎么接起来

```text
写入时        持久 artifact：ADR 三条件、glossary 只是 glossary、ticket 不写路径
                      ↓ 少写会烂的东西
边界上        会话窗口：phase boundary 五选一，每段 context 都有死亡时刻
                      ↓ 不带着上一段的噪声开工
收尾          agent 环境：/retro 把这次摩擦变成下一次的检查、标准、导航
                      ↓ 下一次的写入时闸门更准
横切          漂移：术语进 glossary、决定进 ADR、范围进 out-of-scope、目标重画就另起一次
```

前三条构成闭环：`retro` 改的是下次"写入时"的闸门，边界重置保证每次开工都不带着上一段的噪声。横切的漂移不靠"防"而靠"留痕"：漂移允许发生，但每次都要落在某个 artifact 上，好让下一次讨论不从零开始。

**这套体系并不排斥回头对账。** 代码有 `/improve-codebase-architecture`（"随时有空就跑一次"，[`ask-matt`:58](../../skills/engineering/ask-matt/SKILL.md#L58)），环境有 `/retro`。缺的既不是"对账"这个动作，也不是意愿，而是**对账的对象里没有 spec 语料这一格**。见[没有主人的那一格](./the-gap.md)。

## 继续阅读

- [主回答](./answer.md)：三个位置、一个横切、一个缺口
- [没有主人的那一格](./the-gap.md)：这套机制没覆盖的地方
- [用法清单](./playbook.md)：九个可执行动作
- 技能源文件：[ask-matt](../../skills/engineering/ask-matt/SKILL.md)、[PHASE-BOUNDARIES](../../skills/engineering/ask-matt/PHASE-BOUNDARIES.md)、[writing-for-agents](../../skills/productivity/writing-for-agents/SKILL.md)、[domain-modeling](../../skills/engineering/domain-modeling/SKILL.md)、[wayfinder](../../skills/engineering/wayfinder/SKILL.md)、[retro](../../skills/engineering/retro/SKILL.md)
