# 他的 skill 为什么能这么短：短是判据的副产品，不是目标

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [哪些是他的](./provenance.md)

口径先说清：体量与成分为 `upstream/main`（`49dd158`，2026-10-09）的 27 个 promoted skill；官方文档的判断取自 Agent Skills 规范、Claude Code 文档与 Anthropic 工程博客；Matt 的原文取自他的 skill 正文与 aihero.dev。

## 直接回答

**他没有任何行数目标。** 官方给的是"500 行以内"这条上限，而他真正的规则只有一条：**删掉这一行，agent 的行为会变吗？** 不会变就删。剩下的是通过判据的行，所以"短"是结果，不是被追求的东西。他自己点破过这个陷阱：

> "Agents told to 'streamline' optimise for length, because length is the thing they can see. The no-op test checks behaviour, not style." —— [skills-writing-for-agents](https://www.aihero.dev/skills-writing-for-agents)

在这个判据之上，还有三个动作让留下的内容占用更小、且不再长回来：

1. **归置**：留下的内容按"多快会被需要"排进一个阶梯，只有某些分支才用到的材料推到指针后面。
2. **措辞**：用模型预训练里已有的**主导词（leading word）**替换整段解释。
3. **围栏**：目录级禁止增长——"能由现有 skill 组合出来的行为，不给新 skill。"

![27 个技能的体量分布与内容成分](./figures/anatomy.svg)

## 先给"短"一个准确的数字

27 个 promoted skill，中位 **71 行**、约 **4.1 KB**，最短 7 行，最长 170 行。三个 7 行的技能正文都只有一句"调用某个 skill"。16 个是 user-invoked，它们的 description 不进入模型的常驻索引。

成分比体量更能说明问题。同样 1854 行里：

| 成分 | 占比 | 说明 |
| --- | --- | --- |
| 空行 | 35% | 分块与呼吸，让每段可被单独读 |
| 散文 | 19.5% | 解释与理由 |
| 列表 | 18.3% | 步骤与规则 |
| 标题/结构 | 15.2% | 结构与分支 |
| 代码块 | 12% | 模板、命令、判据 |
| Markdown 表格 | **0%** | 37 个 SKILL.md 里一个表格都没有 |

也就是说：**散文不到两成；近一半的行是结构。** 他不是把内容写短了，是把"解释性散文"换成了"可执行的清单、模板和判据"。顺带一个反直觉的对照：这个 fork 的手册页有 885 行 Markdown 表格——表格是给人看的排版，不是给 agent 看的指令。

## 官方上限与他的实际做法差 7 倍

![官方给的是上限，不是目标](./figures/ceiling.svg)

官方两处文档说的是同一句：**"Keep your main SKILL.md under 500 lines"**（[Agent Skills 规范](https://agentskills.io/specification)、[Claude Code 文档](https://code.claude.com/docs/en/skills)），外加正文 &lt; 5000 token 的软建议。**没有官方最低值，也没有任何官方文字建议远低于 500。**

对照之下：

| 集合 | 中位 | 最大 |
| --- | --- | --- |
| Anthropic 官方插件市场（n=10） | **510 行**（正好压在上限上） | 834 行 |
| Anthropic `anthropics/skills`（13 个，字节口径） | 9,390 B | 105,146 B |
| **Matt 的 promoted 集合（n=27）** | **71 行 / 4,123 B** | 170 行 / 12,594 B |

所以结论不是"官方允许 500 所以他写 71"。同样面对一个上限，官方自己的市场包中位数正好压线，而他低了一个数量级。差别不在上限，在他用什么决定每一行的去留。

## 机制一：唯一真正的判据

他的做法是把官方那句"拿不准就测"下沉到**句子级**，并给它一个名字和一套裁定规则：

- **命名**：不改变行为却占用上下文的指令叫 **no-op**。
- **执行**：逐句过，不是逐段过。
- **裁定**：有分歧时不辩论——"settle a disagreement about it by running the document, not by arguing"。
- **不可反驳的诊断信号**：**"Duplication is the most reliable sign a document was never tested."**（同一含义出现在两处，说明这份文档从没被真正跑过。）

配套的三个失败模式，都是"文档腐烂"的具体机制，各自有修复动作：

| 失败模式 | 原文 | 修复 |
| --- | --- | --- |
| **Duplication** | 同一含义出现在两处 | 收敛到一个事实源 |
| **Sediment** | "stale layers that settle because adding feels safe and removing feels risky, until you must core down through them to find what is still live" | 逐行 relevance 检查 |
| **Sprawl** | "a document simply too long, even when every line is live and unique" | 沿阶梯下推、按分支或序列拆分 |

**为什么这一条能带来体量下降。** 因为它的默认动作是删除，而不是解释：**"Its default fix is to delete, not to explain."** 让 agent 写指令，它会把大部分字数花在解释模型早就知道的事情上；这些行正是 no-op。[Anthropic 官方](https://agentskills.io/skill-creation/best-practices)也有同一个测试（"Would the agent get this wrong without this instruction? If the answer is no, cut it."），差别在于他要句句执行、并且用运行结果裁定。

## 机制二：留下的东西放哪

判据决定"留不留"，第二个问题决定"放哪"。他把所有材料排进一个**信息层级阶梯**：

```text
SKILL.md 正文（步骤 + 每次都要的参考）
  └── disclosed reference：同目录的兄弟文件，指针带触发条件
        └── external reference：skill 系统外，任何文档都能指向
```

关键判断只有一句：**每个分支都要的放正文，只有某些分支才到的推到指针后面。** 这不是省 token 的技巧，他明确说这是"保护层级"的方式。

实测支持这个结构：[`prototype`](../../skills/engineering/prototype/SKILL.md) 的正文只有 26 行，而它背后的 `LOGIC.md` 与 `UI.md` 合计 12,949 字节——**最外层只占整个 skill 的 18%**。`triage`、`setup-matt-pocock-skills`、`domain-modeling` 也都在 34% 到 40% 之间。反过来，8 个带兄弟文件的 skill 里，兄弟文件最长 207 行，说明"推下去"是有限度的：**推得太深，材料就触达不到，等于没有。**

指针本身也是一行常驻成本，所以它有自己的纪律：把主导词前置、**一个触发对应一个分支**（同义词重命名同一个分支，等于把一个分支写了两遍）、砍掉正文已经承载的身份信息。

## 机制三：用更少的 token 装同样多的行为

这是官方文档里**没有**的一条。**主导词（leading word）**指的是模型预训练里已经存在的紧凑概念——*tight*、*red*、*seam*、*fog of war*、*tracer bullet*——被当作词的 token 反复使用，而不是被展开成句子：

> "a compact concept already living in the model's pretraining that the agent thinks with while running the document... Repeated as a token, never as a sentence."

它同时在两个地方起作用：**在正文里锚定执行**（agent 每次看到这个词就走同一套行为），**在指针里触发调用**（你的 prompt、文档、代码里出现同一个词，agent 更容易够到这份材料）。他的操作建议是反向的：假设每份文档里都藏着可以用主导词退休的复述，去找它们。

极限案例是 `wait-what`——7 行，机制就是名字本身。CHANGELOG 里的理由写得比任何解释都清楚：

> "Concision skills fail by growing — a 400-line skill still leaves the model verbose — so this one is a single precise leading word and nothing else." —— [CHANGELOG.md](https://github.com/mattpocock/skills/blob/main/CHANGELOG.md)

同一条还解释了他为什么不选 `/tldr`、`/no-fluff` 这类名字：描述**输出**会让模型砍词、丢掉你缺的上下文；命名**听者的状态**才能同时要到"更少的话"和"我缺的那点背景"。

## 机制四：怎么防止它长回来

前三招都作用于单份文档；第四招作用于集合：

- **按组合判据拒绝新增**：**"If you can compose the behaviour from existing skills, it doesn't get a new skill."**（[new-skills.md](https://github.com/mattpocock/skills/blob/main/.out-of-scope/new-skills.md)）
- **把维护成本说清楚**：**"The shorter and fewer the skills, the cheaper they are to keep correct."**（同一文件）每个 skill 都是永久维护面：要跟其他 skill、文档页、路由表、插件清单同步。
- **门槛与篇幅无关**：SCOPE.md 明写 **"Size is irrelevant: a one-word fix and a rewrite face the same bar."** 收不收只看两条：有没有真实观察到的失败、是否符合哲学。这防的是另一件事——别因为"反正只加一行"就放进来。
- **让长度有向下的压力**：`retro` 的定位就是让环境文件变短——**"your `AGENTS.md` gets shorter over time, not longer"**；同一篇里说 `AGENTS.md` / `CLAUDE.md` 只适合放导航指针。

## 支撑这一切的三个洞察

前面是手法，这一节是他对手法的解释。三条都能在他自己的文字里找到出处。

**一、读者是"已经读完一切的读者"。** 这是最根本的一条，也是他解释"为什么难"的方式：

> "You are the author; the agent is the reader. That is what makes it hard. You write for a reader that has already read everything, so **explanation is waste and precision is the whole job**."

给一个什么都读过的读者写文档，解释是纯浪费，精确才是全部工作。所以"短"不是风格选择，是这个读者模型推出的必然结果。

**二、注意力预算是真的，而且它的失效方式很反直觉。** 他对注意力的描述是：

> "Each token has a finite amount of influence to distribute across the rest of the context... **The instruction never gets quieter... but as the context grows, the room gets louder around it.**" —— [attention-budget](https://www.aihero.dev/ai-coding-dictionary/attention-budget)

指令不会变小声，是房间变吵了。这解释了两件事：为什么多余的行不是"无害的冗余"（它们抬高噪声底），以及为什么"写得客气一点、解释得充分一点"会让效果更差。

**三、文档腐烂有它自己的动力学。** sediment 的定义点出了机制：**加进去感觉安全，拿出去感觉危险**。所以默认状态一定是只增不减，除非有反向的力——这就是为什么他需要一个判据、一个删除动作、和一套围栏，而不是一句"保持简洁"。

## 证据：这些主张被执行过

![主张被执行过的证据](./figures/the-cuts.svg)

| 动作 | 幅度 | 时间 | 理由（原文要点） |
| --- | --- | --- | --- |
| `tdd` 重塑为 reference-only | 111 → 38 行（−66%） | 2026-06-29 | 红绿循环"已被模型自带的主导词锚定"，逐步 Workflow"只是在复述它"；refactor 阶段搬到 `code-review`（它的单一归属地） |
| `grill-with-docs` 抽出引擎 | 88 → 7 行 | 2026-05-31 | 同时抽出 `grilling`（0 → 30 行）。今天两者合计 37 行，比合并前的 88 行少 58%，而引擎被三个入口共用 |
| 描述 token 成本 | **−63%** | v1 | 两个动作：把纯人工入口标成 user-invoked（description 不再常驻）、把重复的访谈循环抽成一个 model-invoked 引擎 |
| 整个 skill 删除 | 4 个 | 各版本 | `caveman`（与另一个重复）、`zoom-out`（没人用）、`write-a-skill` → 改名 → 再改名、`resolving-merge-conflicts`（"合并冲突是 harness 的事，不是 skill 的事。没人会选择不做它。"） |
| `CONTEXT.md` → `GLOSSARY.md` | 改名 | v1.3 | 判据不是审美而是触发失败："它没能让 agent 在对的时机把文件拉进来"；同一段还写"这个文件自己也一路缩水，缩到只剩一份术语表" |

注意最后两条：**删除的判据是"它有没有在正确的时机起作用"，不是"它写得好不好"。** 这跟机制一是同一个判据在不同尺度上的应用。

## 哪些是他的（结论）

![哪些是官方已经写明的，哪些是他补上的](./figures/moves.svg)

逐条比对之后（明细见[哪些是他的](./provenance.md)）：

- **官方已经写明**：500 行上限、渐进披露（官方称之为"核心设计原则"）、指针要带触发条件、行为变化测试本身。
- **官方文档里找不到**：no-op 的命名与逐句执行、单一事实源、主导词、两种负载（context load / cognitive load）、按序列切分、目录级禁止增长。
- **归因**：他的很多概念有明确来源——"smart zone"来自 Dex Horthy / HumanLayer；访谈技法来自 Anthropic 的 Thariq Shihipar；"指令预算约 150–200 条"来自 HumanLayer；"tracer bullet"来自《程序员修炼之道》；"design tree"来自 Brooks 的 *The Design of Design*；"ubiquitous language"来自 Evans 的 DDD。

所以准确的说法不是"他发明了一套方法"，而是：**他从平台规范、软件工程经典和他的同行那里取来材料，补上了命名、判据的严格程度和围栏，然后在自己每天用的集合上反复执行。**

## 你可以怎么用

1. **不要定行数目标。** 定"每份不超过 100 行"会直接掉进他自己警告过的陷阱：agent（和人）都会为长度优化，因为长度是看得见的东西。
2. **逐句问行为判据。** 删掉这一行，agent 的行为会变吗？不会就整句删掉，不要"改短一点"。有分歧就跑一遍，别辩论。
3. **删掉的东西必须有去处。** 要么模型已经会（tdd 的 Workflow），要么另有归属（refactor → code-review），要么整个行为被别的东西覆盖。找不到去处的删除通常是丢功能。
4. **一个含义一个家。** 发现同一件事写了两遍，先问它该住在哪，然后把另一处改成指针。
5. **把整段解释换成主导词。** 找一个模型预训练里已有的词，让它在全文反复出现。
6. **给自己一个围栏。** 最省事的一条：新东西必须先回答"能不能由现有东西组合出来"。
7. **让长度有向下的力。** 定期问"哪些常驻内容是 no-op"，而不是只问"还缺什么"。

## 一个诚实的边界

- 我做的是对**当前 upstream/main** 的分析。本地 fork 落后 46 个 commit，直接量本地会得到偏旧的数据，本文所有体量数字都取自上游。
- **他自己从来没有说过"skill 应该多少行"。** 所有能找到的一手材料里都没有行数规则；小体量是行为判据加上 token 预算的结果。把它读成"他在追求短"是误读。
- 官方文档我只覆盖了能抓取的那几页（Agent Skills 规范、Claude Code 的 skills 与 best-practices 两页、Anthropic 工程博客）。API 侧的 "Skill authoring best practices" 页面存在但抓不到正文，所以"官方未记载"这个判断是**这几页范围内**的结论，不是全称否定。
- 归因部分里，有些来自播客 show notes 而非 Matt 本人书面表述，已在[哪些是他的](./provenance.md)里逐条标注一手或二手。

## 继续阅读

- [哪些是他的：逐条比对与思想来源](./provenance.md)
- 理论原文（当前行为）：[`writing-for-agents`](../../skills/productivity/writing-for-agents/SKILL.md)、[`SKILL-MECHANICS.md`](../../skills/productivity/writing-for-agents/SKILL-MECHANICS.md)、[设计哲学（失败模式清单）](../../_digest/system/design-philosophy.md)
- 官方文档：[Agent Skills 规范](https://agentskills.io/specification)、[skill 编写最佳实践](https://agentskills.io/skill-creation/best-practices)、[Anthropic 工程博客](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
- 他的公开表述：[skills-writing-for-agents](https://www.aihero.dev/skills-writing-for-agents)、[5 Agent Skills I Use Every Day](https://www.aihero.dev/5-agent-skills-i-use-every-day)、[v1 changelog（−63%）](https://www.aihero.dev/skills/skills-changelog-v1-announcement)、[AI coding dictionary](https://www.aihero.dev/ai-coding-dictionary)
- 相邻问题：[11：长期项目里的 context 腐化与方向漂移](../11_spec-accumulation-context-rot-and-direction-drift/answer.md)、[02：装很多 skill 会不会挤占 context](../02_will-too-many-skills-overload-context/answer.md)
