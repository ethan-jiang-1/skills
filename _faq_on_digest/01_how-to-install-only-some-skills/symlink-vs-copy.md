# 应该复制还是 symlink？

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [安装与分发](../../_digest/system/installation.md)

对一般使用者而言，先不要从 `cp` 或 symlink 开始，而是先选分发方式：Claude Code plugin 提供托管副本，`npx skills` 提供项目里的可编辑文件。这两条都是支持的用户路径。

| 方式 | 文件归谁维护 | 更新特性 | 适合谁 |
| --- | --- | --- | --- |
| Claude Code plugin | 上游 plugin | 跟随发布版本 | 想订阅整套 promoted 集合的人 |
| `npx skills` 安装的文件 | 当前项目/团队 | 由团队决定何时更新 | 想挑选或修改 skill 的人 |
| checkout 的 symlink | 本地 checkout | checkout 变化立刻可见 | 仓库维护者与本地开发者 |

symlink 的优势不是“更高级的安装”，而是让同一个 checkout 成为唯一编辑点。它的代价也相同：checkout 被移动、删除或切换到不兼容版本时，所有链接都受影响。

本仓库的 [`scripts/link-skills.sh`](../../scripts/link-skills.sh) 已明确标为 dev-only 工具。它把 `engineering/`、`productivity/` 和 `in-progress/` 的 skill 链接到维护者本机的 harness 目录（`deprecated/` 与 `misc/` 均排除），不能替代 plugin 或 `npx skills` 的公开安装与更新流程。旧项目迁移到这层以及全局层如何保持最新的做法见 [06](../06_how-to-update-global-and-project-skills/answer.md)。
