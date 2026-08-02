# 怎样把旧项目的本地 skill 迁移到全局链接层？

> [FAQ 首页](../README.md) · [直接回答](./answer.md) · [`scripts/link-skills.sh`](../../scripts/link-skills.sh)

我维护这个 skills 仓库，并已把 checkout 链接到本机的全局 skill 目录。许多旧项目仍有早期的 `.claude/skills`、`.agents/skills` 或 `.codex/skills` 本地副本。我想逐个项目把这些副本换成指向全局层的 symlink，同时清理仓库历史中已经改名、合并或废弃的 skill 目录。

这不是普通用户的安装路径。它会替换或删除名称落在当前或历史清单中的项目本地目录，因此必须先 dry run 并处理同名的项目自有 skill。
