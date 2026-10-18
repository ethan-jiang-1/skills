# setup-matt-pocock-skills 会在这个 repo 里写什么

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [setup 源码](../../skills/engineering/setup-matt-pocock-skills/SKILL.md)

本页列出 setup 运行一次之后的落盘产物，供"跑完想验收"或"以后想手改"时对照。当前行为以 [SKILL.md](../../skills/engineering/setup-matt-pocock-skills/SKILL.md) 为准；它是 prompt 驱动的 skill（探索、呈现、确认、再写），不是确定性脚本。

## setup 本体在哪儿、是什么

setup 不是 bash 脚本，也没有任何可执行文件：整个 skill 就是一个装着 Markdown 的文件夹。主文件 `SKILL.md` 是一份操作说明书（frontmatter 元数据 + 步骤正文），其余是它写配置时用的种子模板。你输入命令后，agent 把说明书读进上下文，按步骤执行（探索仓库、逐节提问、写文件）；"运行者"是模型，不是 shell。

- 源头（上游项目源码）：`skills/engineering/setup-matt-pocock-skills/`
- 本机全局安装：`~/.agents/skills/setup-matt-pocock-skills/`（`~/.claude/skills/` 下是 symlink 指向它）
- 触发方式：由人输入 `/setup-matt-pocock-skills`（Claude Code；Codex 用 `$名字`）。它是 user-invoked（frontmatter 标了 `disable-model-invocation: true`），故意不出现在模型可自行调用的技能目录里，模型不能替你决定初始化一个项目。

## 落盘产物

| 产物 | 位置 | 作用 |
| --- | --- | --- |
| `## Agent skills` 块 | repo 根目录已有的 `CLAUDE.md` 或 `AGENTS.md`（优先改 `CLAUDE.md`，其次 `AGENTS.md`；两者都不存在时会问你要建哪个，不替你选） | 两到三行索引：issue tracker、领域文档布局始终写入，triage 标签行仅当 `triage` skill 已安装时才写入；各自指向 `docs/agents/` 下的详情文件 |
| issue tracker 配置 | `docs/agents/issue-tracker.md` | 记录 issue 放哪：GitHub（`gh` CLI）、GitLab（`glab` CLI）、本地 markdown（`.scratch/<feature>/`），或按你描述记录的其他 tracker；GitHub/GitLab 模板带"PR 作为请求面"开关，默认关 |
| triage 标签 | `docs/agents/triage-labels.md` | 仅当 `triage` skill 已安装才有此文件；默认五个角色标签（`needs-triage`、`needs-info`、`ready-for-agent`、`ready-for-human`、`wontfix`），可按现有 tracker 的习惯覆盖，避免重复建标签 |
| 领域文档布局 | `docs/agents/domain.md` | single-context（根 `GLOSSARY.md` + `docs/adr/`，默认，不问）或 multi-context（根 `GLOSSARY-MAP.md` 指向多个 `GLOSSARY.md`；探索到 monorepo 信号才提出并确认） |

## 之后的维护

- 这些文件都是普通 Markdown，直接编辑即可；skills 在运行时读取它们。
- 重跑 `/setup-matt-pocock-skills` 只在换 issue tracker 或想从头来过时才需要。
- `GLOSSARY.md` 的内容不是 setup 写的：setup 只定布局和消费规则，词表与决定由 `domain-modeling` 在实际工作里维护。
