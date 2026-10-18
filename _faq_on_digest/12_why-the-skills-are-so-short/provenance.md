# 哪些是他的：逐条比对与思想来源

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [问题原文](./question.md)

这一页回答"他的洞察到底新在哪"。方法是把两边的文档逐条摊开比对，然后交代概念的来源。**比对是在我实际抓取并读过的官方页面上做的**（下表列出），"官方未记载"是这些页面范围内的结论，不是全称否定。

## 一、逐条比对

| 手法 | 官方文档有吗 | Matt 的做法 |
| --- | --- | --- |
| **行数上限** | **有**。"Keep your main `SKILL.md` under 500 lines"，另有正文 &lt; 5000 token 的软建议 | 实际中位 71 行。官方是上限，他没有任何低于它的目标 |
| **渐进披露** | **有，而且被称作核心原则**："Progressive disclosure is the core design principle that makes Agent Skills flexible and scalable." | 有，但**改了目的**："Not primarily a token optimisation: it is how the hierarchy is protected." |
| **指针要写触发条件** | **有机制、有例子**："Read `references/api-errors.md` if the API returns a non-200 status code" is more useful than "see references/ for details." | 有，**命名并推广**：把"skill 的 description"和"AGENTS.md 里指向某文档的一行"认定为同一种对象 |
| **行为变化测试** | **有**。对 CLAUDE.md 与对 skill 各说了一遍："Would the agent get this wrong without this instruction? If the answer is no, cut it." | 有，且**下沉到句子级**、命名为 no-op、并规定争议以运行裁定而非辩论裁定 |
| **指针的分支纪律**（一个触发对应一个分支、主导词前置） | 未记载。官方只说"要告诉 agent 何时加载"，没有约束触发条件怎么写 | 有，写成可执行规则 |
| **单一事实源** | 未记载。规范里最接近的是结构规则（引用只到一层深），不是"同一含义不写两遍" | 有，且用于**物理搬家**（`tdd` 的 interface 笔记搬进 `codebase-design`） |
| **主导词** | 未记载。最接近的是 description 里"要包含帮助 agent 识别任务的关键词"——那讲的是**调用**，不是词在正文里干活 | 有，且指出**双重作用**：正文里锚定执行、指针里触发调用 |
| **两种负载** | 部分。官方有 token 预算（元数据约 100 token、正文 &lt; 5000、压缩后 5000/25000），但没有把它拆成"模型窗口成本"与"人的记忆成本" | 有：**"The human is the index"**，并且明确 cognitive load **不该被最小化**——它是人保有决定权的代价 |
| **按序列切分** | 未记载。官方拆分建议按**相关性**："certain contexts are mutually exclusive or rarely used together" | 有：**"split a run of steps where the post-completion steps tempt the agent to rush the one in front of it"** |
| **完成判据作为杠杆** | 未记载 | 有：判据的清晰度对抗提前完成，判据的强度驱动工作量 |
| **共置、sprawl、sediment、negation** 作为命名的失败模式 | 未记载 | 四个都有定义和修复动作 |
| **目录级禁止增长** | 未记载 | 有：**"If you can compose the behaviour from existing skills, it doesn't get a new skill."** |

**读法。** 机制层面大部分是公共知识：渐进披露和指针机制官方讲得很清楚，no-op 测试本身也是官方的。他真正加的是**词汇表和决策程序**，以及一个官方没有的东西——把上限当上限、把判据当目标。

## 二、概念的来源

他有明确的引用习惯，很多概念不是他造的。分清这一点，比记住"他很会写"有用。

| 概念 | 来源 | 证据强度 |
| --- | --- | --- |
| **smart zone / dumb zone** | Dex Horthy（HumanLayer） | **二手**：播客 show notes 这么写；我在 aihero.dev 上搜 "Horthy" 零命中，所以他自己没有书面归因过 |
| **`/pr` 的可视化模板** | Dex Horthy 的 `show-me` skill | **一手**：仓库 `skills/engineering/pr/CREDITS.md` 写"almost word for word"；选择复制而非依赖，理由是"a hard dependency would break standalone installs" |
| **访谈技法（grill-me 的原型）** | Thariq Shihipar（Anthropic，Claude Code 团队） | **二手**：播客 show notes 与 Pragmatic Engineer 的 takeaway 都这么说 |
| **指令预算（约 150–200 条）** | HumanLayer 的 *writing a good CLAUDE.md* | **一手**：Matt 自己的 AGENTS.md 文章引用了这句话 |
| **tracer bullet** | 《程序员修炼之道》（Hunt & Thomas） | **一手**：README 的题词引用该书，并有专门文章 |
| **design tree** | Frederick P. Brooks, *The Design of Design* | **一手**：Matt 原话"The concept of a 'design tree' comes from *The Design of Design* by Frederick P. Brooks." |
| **tactical vs strategic programming** | John Ousterhout, *A Philosophy of Software Design* | **二手**：播客 show notes 与 Pragmatic Engineer |
| **ubiquitous language → `GLOSSARY.md`** | Eric Evans, DDD | **一手**：他在 README 的动机一节里点名，并称这是"这个仓库里可能最酷的技术" |

所以他做的是**跨域搬运**：把软件工程的经典概念（设计树、tracer bullet、通用语言、战术/战略编程）搬到"写 agent 文档"这个新问题上，再把同行（HumanLayer、Anthropic）在上下文工程上的经验收进来，最后用自己的集合当试验田反复修剪。

## 三、我做这个判断的边界

1. **"官方未记载"是页面范围内的结论。** 我实际读过的页面：Agent Skills 规范、skill-creation 最佳实践、Claude Code 的 `skills` 与 `best-practices` 两页、Anthropic 工程博客。API 侧的 "Skill authoring best practices" 页面**存在但抓不到正文**（该域名在抓取环境里被重定向拦截），所以如果那一页写了主导词之类的内容，我没有看到。
2. **不存在"行数规则"这件事，是"找不到"而不是"他否认"。** 我把能找到的一手材料都过了一遍，没有行数规则；这支持"体量是结果"，但不等于他从未在别处提过。
3. **来源表里标注二手的条目，我没有拿到 Matt 本人的书面表述。** 播客有 show notes 和章节时间戳，但我没有拿到逐字稿；X/Twitter 在抓取环境里完全不可达。
4. **体量数据的口径**：行数与字节数取自 `upstream/main`（`49dd158`，2026-10-09）的 27 个 promoted skill。官方插件市场的行数来自对应仓库的本地 checkout（`anthropics/claude-code` @ `75709ea`），`anthropics/skills` 只有字节数（GitHub Tree API）。两组数字都不是估算。

## 继续阅读

- [主回答](./answer.md)：结论、四条机制与可操作的做法
- 理论原文：[`writing-for-agents`](../../skills/productivity/writing-for-agents/SKILL.md)（他的写法，本身就是这套主张的样例）
- 官方文档：[Agent Skills 规范](https://agentskills.io/specification)、[最佳实践](https://agentskills.io/skill-creation/best-practices)、[Claude Code skills](https://code.claude.com/docs/en/skills)、[Anthropic 工程博客](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
- 思想来源：[Unhandled Exception ep.88 的 show notes](https://unhandledexceptionpodcast.com/posts/0088-mattpocock/)（二手）、[HumanLayer: writing a good CLAUDE.md](https://www.humanlayer.dev/blog/writing-a-good-claude-md)
