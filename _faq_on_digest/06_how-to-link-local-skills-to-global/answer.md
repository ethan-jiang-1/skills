# A

**把 home 下的 global 目录当成唯一真相，逐个进入旧项目迁移。不要再维护一份写死的 22 个名字的列表。**

当前全局层有 **37 个非 deprecated skill**：22 个 Claude 插件会发布的 promoted skill，加上 15 个 `misc/`、`personal/`、`in-progress/` skill。迁移脚本直接从 global 所指向的仓库扫描这个实时清单，因此以后新增 skill 时不用改这里。

它还会读取该仓库的 Git 历史，识别并清理已经退出当前清单的旧名。已验证的迁移链包括：

- `review` -> `code-review`
- `diagnose` -> `diagnosing-bugs`
- `github-triage` -> `triage`
- `domain-model` -> `grill-with-docs`
- `decision-mapping` -> `wayfinding` -> `wayfinder`
- `to-prd` -> `to-spec`；`to-issues`、`to-plan` 收束为 `to-tickets`
- `setup-deep-modules` -> `setup-ts-deep-modules`

历史中其余已退出的名字（例如 `write-a-skill`、`writing-for-agents`、`caveman`、`zoom-out`）也由脚本自动从日志得出，不需要另写一份容易过时的删除表。

从要迁移的**项目根目录**运行。先预览：

```bash
cd /path/to/old-project
bash /Users/bowhead/grillme-skills/_faq_on_digest/06_how-to-link-local-skills-to-global/migrate-project-skills.sh --dry-run
```

确认输出后应用：

```bash
bash /Users/bowhead/grillme-skills/_faq_on_digest/06_how-to-link-local-skills-to-global/migrate-project-skills.sh --apply
```

脚本只检查已经存在的 `.claude/skills`、`.agents/skills`、`.codex/skills`：对当前 37 个有效 skill，把本地目录替换成指向 `$HOME/.agents/skills/<name>` 的 symlink；对 Git 历史中出现、但当前清单中不存在的名字删除本地旧目录。不在这两个集合中的名字完全不碰。若整个 skill 目录本来就是一个 symlink，它已经是集中管理的入口，脚本会跳过它。

先跑 `--dry-run` 很重要：如果项目恰好有一个自定义 skill 与当前或历史名称同名，例如 `tdd` 或 `review`，先把它移到别的名字或目录，再执行 `--apply`。脚本能按仓库历史界定名称范围，但无法从一个普通本地目录可靠地判断它最初是谁写的。

前提是 home 下的 global 层已是最新版本。它不是 `npx skills update` 产生的项目副本；这个 FAQ 针对的是本仓库维护者用 `scripts/link-skills.sh` 建好的全局 symlink 层。
