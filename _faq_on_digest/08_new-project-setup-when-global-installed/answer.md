# 新项目要用这套 skill：全局已装时还要做什么？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [安装与分发](../../_digest/system/installation.md)

## 直接回答

**默认零步骤。** 全局层是用户级安装（canonical 在 `~/.agents/skills`，各 harness 入口齐全），任何一个新项目天然就能看到全部 promoted skill：不需要在项目里再装、复制或链接任何东西。

唯一的条件步骤：**如果这个项目要跑工程 flow，由你（人）在该 repo 根目录运行一次 `/setup-matt-pocock-skills`**。它是项目初始化，把仓库需要的运行期配置写进 repo 文件；它不是第三种安装方式，也跟全局层无关。

## 什么时候这样做

| 新项目里要做的事 | 需要的动作 |
| --- | --- |
| 只用不读仓库配置的 skill：`/grill-me`、`/to-questionnaire`、`/wait-what`、`/handoff`、`/teach`、`/wizard`、`/research` 等 | 什么都不用做，直接用 |
| 要跑消费 `docs/agents/*` 配置的工程 flow：`/grill-with-docs`、`/domain-modeling`、`/to-spec`、`/to-tickets`、`/triage`、`/code-review`、`/diagnosing-bugs`、`/implement` 等 | 人在 repo 里运行一次 `/setup-matt-pocock-skills`；之后不重复 |
| monorepo 或多个领域上下文 | 同样只跑一次 setup；它探索后会提出 multi-context 方案（根 `CONTEXT-MAP.md` 指向多个 `CONTEXT.md`），不需要预先自己搭 |
| 不确定该走哪条流程 | 什么都不用配置，先问 `/ask-matt` |

工程手册给的是宽口径（"首次在新代码库调用工程 skill 前先跑一次 setup"），照做也不会错；严格依赖 setup 产物的是第二行那一族。拿不准就跑一次，成本只是一次对话。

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
