# 新项目要用这套 skill：全局已装时还要做什么？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [安装与分发](../../_digest/system/installation.md)

## 直接回答

**默认零步骤。** 全局层是用户级安装（canonical 在 `~/.agents/skills`，各 harness 入口齐全），任何一个新项目天然就能看到全部 promoted skill：不需要在项目里再装、复制或链接任何东西。

唯一的条件步骤：**如果这个项目要跑工程 flow，由你（人）在该 repo 根目录运行一次 `/setup-matt-pocock-skills`**。它是项目初始化，把仓库需要的运行期配置写进 repo 文件；它不是第三种安装方式，也跟全局层无关。

**什么叫"跑工程 flow"：** 把一件事交给一条互相接力的工程 skill 链去做，而不是只用一两个独立小工具。典型链路：澄清需求（`/grill-with-docs`）→ 固化 spec（`/to-spec`）→ 拆 ticket（`/to-tickets`）→ 领票实现（`/implement`，内部跑 `/tdd`、收尾 `/code-review`）→ 分诊外部报告（`/triage`）、诊断线上问题（`/diagnosing-bugs`）。

这条链的特征是：每一环的输入和产物都是**仓库里的工作对象**，issue、spec、ticket、`GLOSSARY.md`、ADR。这些对象放在哪、叫什么，每个仓库约定不同，skill 猜不出来：ticket 该 `gh issue create` 还是写 `.scratch/` 下的 markdown？标签是 `needs-triage` 还是你们已有的 `bug:triage`？这些仓库事实正是 setup 写下的配置（见 [落盘产物](./what-setup-writes.md)）；不跑 setup，链条就不知道往哪写 issue、用什么标签。

反过来，单独用不进入这条链的 skill（`/grill-me` 问清目标、`/wait-what` 让 agent 重说、`/to-questionnaire` 够到别人的知识、`/handoff` 交接、`/teach` 学习、`/wizard` 生成配置脚本、`/research` 查证），不产出也不消费 issue / spec / ticket 这类工作对象，就谈不上"跑工程 flow"，不需要 setup。判断口诀：**这个 skill 干活时需不需要知道"这个仓库的 issue 放哪、标签叫什么、领域文档在哪"？需要，先跑 setup；不需要，直接用。**

## 什么时候这样做

| 新项目里要做的事 | 需要的动作 |
| --- | --- |
| 只用不读仓库配置的 skill：`/grill-me`、`/to-questionnaire`、`/wait-what`、`/handoff`、`/teach`、`/wizard`、`/research` 等 | 什么都不用做，直接用 |
| 要跑会读写 tracker 与项目配置的工程 flow：`/to-spec`、`/to-tickets`、`/triage`、`/wayfinder`、`/code-review`、`/implement-spec` | 人在 repo 里运行一次 `/setup-matt-pocock-skills`；之后不重复 |
| monorepo 或多个领域上下文 | 同样只跑一次 setup；它探索后会提出 multi-context 方案（根 `GLOSSARY-MAP.md` 指向多个 `GLOSSARY.md`），不需要预先自己搭 |
| 不确定该走哪条流程 | 什么都不用配置，先问 `/ask-matt` |

工程手册给的是宽口径（"首次在新代码库调用工程 skill 前先跑一次 setup"），照做也不会错；严格依赖 setup 产物的是第二行那一族。`/grill-with-docs`、`/domain-modeling`、`/diagnosing-bugs`、`/implement` 不读这些配置文件（但它收尾驱动的 `/code-review` 需要）（领域文档由 `/domain-modeling` 按需懒建，`/diagnosing-bugs` 读的是"如果存在"的 `GLOSSARY.md`），跑一次 setup 只是省掉后面补配置。拿不准就跑一次，成本只是一次对话。

## 三件不要做的事

1. **不要在项目里再装一份**（`npx skills add` 项目级复制，或往项目 `.claude/skills`、`.agents/skills` 里拷贝）。全局层已经是这些 skill 名的唯一 owner，项目级副本只会制造同名双宿主，06 清扫的那类事故正是这么来的。
2. **不要叠加安装 Claude Code plugin**。plugin 与 `npx skills` 全局层会同名双宿主，安装规则是"pick one"；本机已选定全局层。
3. **不要把项目链接到 mattpocock-skills 研究 checkout**。全局层与研究仓库零耦合是既定不变量，任何指向该 checkout 的 symlink 或引用都在破坏它。

另外，**不需要预建 `AGENTS.md` 或 `CLAUDE.md`**。skill 本身不依赖它们；如果跑了 setup 且 repo 里两者都不存在，setup 会问你要建哪一个，不会替你选。

## 为什么

全局安装发生在用户级，作用域是"这台机器的这个用户"，而不是某个项目。项目只是 skill 的使用现场；skill 需要的仓库信息（issue tracker 在哪、标签叫什么、领域文档放哪）属于运行期配置，由 setup 在现场一次性写入，而不是由安装预置。user-invoked 与 model-invoked 的可见性差异（前者不进模型目录、由人显式触发）见 [03](../03_does-skill-need-special-config-for-slash-command/answer.md)。

## 继续阅读

- [setup 会在这个 repo 里写哪些文件](./what-setup-writes.md)
- [两种安装路径与安装后的第二步](../04_the-correct-way-to-install/answer.md)
- [本机全局安装与更新策略](../06_how-to-update-global-and-project-skills/personal-global-setup.md)
- [setup 的当前行为（源码）](../../skills/engineering/setup-matt-pocock-skills/SKILL.md)
