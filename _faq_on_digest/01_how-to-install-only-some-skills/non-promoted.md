# 不在 promoted 集合的 skill 能装吗？

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [安装与分发](../../_digest/system/installation.md)

可以把“能被某个 harness 发现”和“仓库承诺支持”分开看。

| Bucket | 含义 | 是否属于公开发布承诺 |
| --- | --- | --- |
| `engineering/`、`productivity/` | 日常工程与工作流能力 | 是，属于 promoted 集合 |
| `misc/` | 保留但不推广的工具 | 否 |
| `in-progress/` | 公开 beta：欢迎试用并反馈，不随 plugin 发布 | 否 |
| `deprecated/` | 已退役（当前为空：退役即删除，由 changeset 说明替代者） | 否，不应安装 |

`personal/` bucket 在 2026-08 已被删除（连同其中的 edit-article 和 obsidian-vault）。

Claude Code plugin 的 [`skills` manifest](../../.claude-plugin/plugin.json) 明确只分发 promoted 目录。这个边界保证发布、README 与公开 docs 指向同一组能力；它不是文件格式能否运行的判定。

若要试验非 promoted skill，把它当作本地实验：先读其 `SKILL.md`，确认目标 harness 的发现方式，再自行承担兼容性和后续维护。不要依据 plugin manifest 推断第三方文件安装器是否会在某个版本的界面中展示它；那是安装器自己的行为。

维护者用的 [`scripts/link-skills.sh`](../../scripts/link-skills.sh) 只链接 `engineering/`、`productivity/` 和 `in-progress/` 三个 bucket 的 skill（`deprecated/` 和 `misc/` 都被排除——2026-09 #1025 起 `misc/` 也不再链接，理由是"日常不用的东西不该出现在 daily-driver skill 目录"），正好说明"本地开发可见集合"和"公开 plugin 发布集合"是两条不同边界。
