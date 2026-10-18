# Skills FAQ

这里回答的是“现在该怎么做”的具体问题。要理解这套系统为什么这样设计，读 [系统导读](../_digest/README.md)；要确认某个 skill 今天究竟会做什么，回到对应的 bucket 索引（[engineering](../skills/engineering/README.md)、[productivity](../skills/productivity/README.md)）或它链接的 `SKILL.md`。三者分工不同：FAQ 给决策，`_digest` 给模型，源码给当前行为。

## 从问题进入

| 你的问题 | 先读 | 再深入 |
| --- | --- | --- |
| 我只想装几个 skill，可以吗？ | [01：选择性安装与依赖](./01_how-to-install-only-some-skills/answer.md) | [安装与分发](../_digest/system/installation.md) |
| 装很多 skill 会占满 context，或让模型选错吗？ | [02：context 与调用模式](./02_will-too-many-skills-overload-context/answer.md) | [调用模型](../_digest/system/invocation-model.md) |
| 为什么有的 skill 能直接输入命令，有的看不见？ | [03：发现与命令界面](./03_does-skill-need-special-config-for-slash-command/answer.md) | [SKILL.md 结构解剖](../_digest/system/skill-anatomy.md) |
| 到底该选 plugin 还是 `npx skills`？ | [04：正确安装方式](./04_the-correct-way-to-install/answer.md) | [安装与分发](../_digest/system/installation.md) |
| 我想把整套工程流程跑起来。 | [05：完整工程工作流](./05_comprehensive-install-for-serious-engineers/answer.md) | [系统总览](../_digest/system/README.md) |
| 上游更新了，我的 skill 怎么跟上？ | [06：更新本地 skill](./06_how-to-update-global-and-project-skills/answer.md) | [安装与分发](../_digest/system/installation.md) |
| 我的工作对象是 PPT、PDF、报告或方案，能借鉴工程 flow 吗？ | [07：迁移到办公信息加工](./07_can-engineering-skills-transfer-to-office-information-workflows/answer.md) | [Artifact Boundary](../_digest/patterns/artifact-boundaries.md) |
| 全局已经装好，新项目里还要做什么？ | [08：新项目接入](./08_new-project-setup-when-global-installed/answer.md) | [本机全局安装与更新策略](./06_how-to-update-global-and-project-skills/personal-global-setup.md) |
| 我想做智能体应用，需求还模糊：怎么摸清意图并形成初步计划？ | [09：需求工程的 skill 选择](./09_skills-for-requirements-engineering-of-agent-apps/answer.md) | [Skill Graph](../_digest/patterns/skill-graph.md) |
| AI 把代码写完了：怎么验收、评估、确保质量？ | [10：验收评估与质量](./10_skills-for-accepting-and-evaluating-ai-built-software/answer.md) | [Decision Gates](../_digest/patterns/decision-gates.md) |
| spec 和决定越堆越多，context 会腐化、方向会漂移，有没有机理上的预防？ | [11：Context 腐化与方向漂移](./11_spec-accumulation-context-rot-and-direction-drift/answer.md) | [Artifact Boundary](../_digest/patterns/artifact-boundaries.md) |
| Matt 的 skill 为什么能写得那么短？他是怎么做到的？ | [12：为什么这么短](./12_why-the-skills-are-so-short/answer.md) | [设计哲学](../_digest/system/design-philosophy.md) |

## 阅读路径

**只想马上开始。** 先读 [04](./04_the-correct-way-to-install/answer.md)：它会先帮你选分发方式。使用工程流程时，再运行一次 `/setup-matt-pocock-skills`。不知道下一步该走什么流程时，用 `/ask-matt`。

**想理解完整系统。** 先读 [系统总览](../_digest/system/README.md)，再读 [调用模型](../_digest/system/invocation-model.md) 和 [Skill Graph](../_digest/patterns/skill-graph.md)。需要落到具体安装或迁移动作时，回到本目录的相应问题。

**想知道这些 skill 为什么写得这么短，或者想自己写成这样。** 从 [12](./12_why-the-skills-are-so-short/answer.md) 开始。它用体量统计、成分分析和 CHANGELOG 里的削减记录回答"怎么做到的"，并给出关键结论：他没有任何行数目标，只有一条行为判据。同时逐条分清哪些手法官方文档已经写明、哪些是他补的（[哪些是他的](./12_why-the-skills-are-so-short/provenance.md)），避免把公共知识当成独家方法。

**项目在多个迭代里反复换方向，spec 越积越多。** 从 [11](./11_spec-accumulation-context-rot-and-direction-drift/answer.md) 开始。它把答案分成三个位置（会话窗口、持久 artifact、agent 环境）加一个横切的漂移，并明确标出这套工具链没有覆盖的一格：已经发出去的 spec 谁负责判定作废。主回答给结论与总图，[机制详解](./11_spec-accumulation-context-rot-and-direction-drift/mechanisms.md) 把每条规则落到源码位置，[用法清单](./11_spec-accumulation-context-rot-and-direction-drift/playbook.md) 给九个可以照做的动作，[没有主人的那一格](./11_spec-accumulation-context-rot-and-direction-drift/the-gap.md) 给实测证据与补法。要理解机制背后的模式，配读 [Artifact Boundary](../_digest/patterns/artifact-boundaries.md)。

**工作对象不是代码。** 从 [07](./07_can-engineering-skills-transfer-to-office-information-workflows/answer.md) 开始。它区分可直接使用的 skill、应迁移的方法，以及必须为报告、PPT、PDF 等交付物重新设计的质量门。

**有个智能体应用的想法，需求还很模糊。** 从 [09](./09_skills-for-requirements-engineering-of-agent-apps/answer.md) 开始。前提是技能已用户级全局安装、能被 harness 发现，发现不到先告警排查安装（装法见 [04](./04_the-correct-way-to-install/answer.md) 和 [06](./06_how-to-update-global-and-project-skills/answer.md)）。它只覆盖主流程的前半段：意图澄清、调研、可行性探针，直到 `/to-spec` 和 `/to-tickets` 形成初步计划；构建阶段仍按 [05](./05_comprehensive-install-for-serious-engineers/answer.md) 的完整工作流走。已经有自己需求流程的，看它的[嵌入指南](./09_skills-for-requirements-engineering-of-agent-apps/embed-into-existing-system.md)；想把每个环节用满，看它的[压榨指南](./09_skills-for-requirements-engineering-of-agent-apps/max-leverage.md)。

**AI 把代码写完了，要收货。** 从 [10](./10_skills-for-accepting-and-evaluating-ai-built-software/answer.md) 开始。收货对象是 harness + 传统程序 + 模型调用的混合体，它先教你按确定性分界拆成三类行为再选门：[质量门地图](./10_skills-for-accepting-and-evaluating-ai-built-software/quality-gates.md) 给每道门的判据与证据，[行为评估自建区](./10_skills-for-accepting-and-evaluating-ai-built-software/eval-for-agents.md) 补技能集合的空白，[压榨指南](./10_skills-for-accepting-and-evaluating-ai-built-software/max-leverage.md) 讲每道门怎么用满。它消费的是 09 留下的判据，两个前置同 09。

## 问题的边界

（编号即 FAQ 目录号；下面按主题分组，所以编号不连续。）

### 安装与所有权

- **1** [可以只装一部分 skill 吗？如何处理依赖？](./01_how-to-install-only-some-skills/question.md)
- **4** [到底应该怎样安装这套 skill？](./04_the-correct-way-to-install/question.md)
- **5** [怎样把整套工程工作流用起来？](./05_comprehensive-install-for-serious-engineers/question.md)
- **8** [全局已经装好，新项目里还要做什么？](./08_new-project-setup-when-global-installed/question.md)

### Context 与调用

- **2** [装很多 skill 会不会挤占 context 或误触发？](./02_will-too-many-skills-overload-context/question.md)
- **3** [skill 是否需要额外配置才能出现在命令界面？](./03_does-skill-need-special-config-for-slash-command/question.md)

### Artifact 生命周期与方向漂移

- **11** [spec 和决定越堆越多，context 会腐化、方向会漂移：这套 skill 有没有机理上的预防？](./11_spec-accumulation-context-rot-and-direction-drift/question.md)

02 与 11 处理的是两种不同的 context 成本：02 是**常驻成本**（安装了多少 skill、多少 description 持续可见），11 是**累积成本**（工作过程中沉淀下来的 spec、决定与交接件怎样不烂掉）。两者不重叠，也不互相替代。

### Skill 文档的写作与体量

- **12** [Matt Pocock 的 skill 为什么能写得那么短？他是怎么做到的，背后的思考是什么？](./12_why-the-skills-are-so-short/question.md)

12 与 02 的分工：02 算的是**安装面**的账（多少 skill、多少常驻 description），12 算的是**单份文档内部**的账（每一行为什么留）。两者都用"context 成本"这个词，但不是一个量。

### 跨领域迁移

- **7** [工程 skill 的思路能迁移到办公信息加工吗？](./07_can-engineering-skills-transfer-to-office-information-workflows/question.md)

### 需求工程

- **9** [哪些 skill 适合智能体应用的需求工程：摸清意图、调研、澄清并形成初步计划？](./09_skills-for-requirements-engineering-of-agent-apps/question.md)

### 验收与质量

- **10** [AI 把代码写完了：怎么验收、评估，并确保质量？](./10_skills-for-accepting-and-evaluating-ai-built-software/question.md)

### 更新与维护

- **6** [上游更新了，我的 skill 怎么跟上？](./06_how-to-update-global-and-project-skills/question.md)

06 覆盖两条公开路线（plugin 自动更新、`npx skills` 手动 `update`）的更新机制，另附维护者本地 checkout symlink（`link-skills.sh`，dev-only，不属于公开安装路线）的更新方式。**本机的既定做法（2026-09-22 起）是 `npx skills` 的用户级全局形态**（`add -g`，canonical 在 `~/.agents/skills`，四个 harness 全覆盖；这是本机维护者约定，不在 install-block 的两条公开路线内），架构、更新程序与不变量见 [06 的本机全局安装与更新策略](./06_how-to-update-global-and-project-skills/personal-global-setup.md)。遇到 Codex / Claude Code 的同名副本、嵌套 lock、旧名/断链 skill 或 `$name` 选不中时，先读 [Codex / Claude Code 手工清理入口](./06_how-to-update-global-and-project-skills/README.md)。它以全局 skill 为唯一 owner，处理任意深度目录中的 copy、旧 lock 和旧名；本目录不提供迁移脚本。先确认你走的是哪条路，再按那条路的说明操作。

## 以后怎样追加问题

保留编号目录作为问题历史；新增问题从下一个空闲编号 `11_...` 开始递增。使用 [FAQ 模板](./_TEMPLATE.md)，并遵守这几个规则：

1. `question.md` 写出读者真正会问的问题，而不是 `Q`。
2. `answer.md` 先给一句可执行的结论，再解释适用条件、例外和下一步。
3. 只有一个问题确实有独立维度时才添加补充页；补充页要有解释性标题和回到主回答的链接。
4. 当前行为链接到 `_digest` 和 `skills/**/SKILL.md`。不要把会变化的 skill 数量、token 估算或第三方传闻写成永恒事实。
5. 改动安装、调用或工作流结论时，先核对根目录 `README.md`、相关 `SKILL.md` 和本目录中相邻问题，避免 FAQ 自相矛盾。
