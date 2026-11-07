# 可以只装一部分 skill 吗？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [安装与分发](../../_digest/system/installation.md)

## 直接回答

可以，但**只在复制安装的路线成立**。Claude Code、Codex、Copilot CLI、VS Code 的托管路线发布整包，不能挑选子集；想选单个 skill、保留可编辑副本，或在 Gemini CLI / 其他 harness 中使用时，走 `npx skills@latest add mattpocock/skills`（或 `gemini skills install --path skills/...`）。安装器让你选择 skill 和目标 agent，**记得把 `setup-matt-pocock-skills` 一起选中**（工程流程靠它写出的项目配置）。

不要在同一个 harness 里同时安装托管路线和同名的复制副本，否则同一个 skill 会出现两次。

| 你的目标 | 选择 | 你得到什么 |
| --- | --- | --- |
| 用 Claude Code / Codex / Copilot / VS Code，跟随完整上游集合 | `claude plugin install mattpocock-skills@claude-plugins-official`，或对应 harness 的 marketplace 命令 | 托管、只读、自动更新的完整 promoted 集合 |
| 只要部分 skill，或想修改它们 | `npx skills@latest add mattpocock/skills`（或 Gemini 的 `gemini skills install`） | 项目里的普通、可编辑文件；选择时把 `setup-matt-pocock-skills` 一起勾上 |
| 维护这个仓库的 checkout | [`scripts/link-skills.sh`](../../scripts/link-skills.sh) | 仅供维护者的本地 symlink 层 |

## 选择时不要只看名字

先选你要进入的**工作流入口**，再把它会调用的可复用 skill 一起装上。比如 `/implement` 会使用 `/tdd` 和 `/code-review`；`/grill-with-docs` 会使用 `/grilling` 与 `/domain-modeling`。只装入口而遗漏这些协议，流程会在中途失去所需能力。

工程流程还分为“安装”和“项目初始化”两层。使用 `triage`、`to-spec` 或 `to-tickets` 前，项目需要先运行一次 `/setup-matt-pocock-skills`，让它知道 issue tracker、标签与文档位置。详细关系见 [选择性安装时，哪些关系必须一起考虑？](./dependencies.md)。

## 非 promoted skill 怎么办

`engineering/` 与 `productivity/` 是这个仓库承诺发布和维护的 promoted 集合。其他 bucket（`misc/`、`in-progress/`、`deprecated/`）中的目录即使在文件系统层面可被某个 harness 使用，也不等于它属于 plugin 的支持承诺。2026-08 的上游清理中，`personal/` bucket 已被整体删除，`deprecated/` 的 4 个 skill 也全部移除、目录现仅剩 README（已清空）——非 promoted skill 的数量和存在本身都不是稳定的。

## 继续阅读

- [选择性安装时，哪些关系必须一起考虑？](./dependencies.md)
- [应该复制还是 symlink？](./symlink-vs-copy.md)
- [正确安装方式：先选分发方式](../04_the-correct-way-to-install/answer.md)
- [根目录安装说明](../../README.md)
