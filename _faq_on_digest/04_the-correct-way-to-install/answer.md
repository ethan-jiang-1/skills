# 到底应该怎样安装这套 skill？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [安装与分发](../../_digest/system/installation.md)

## 直接回答

先决定**谁拥有这些文件**，再决定装多少：

| 你的情况 | 推荐路径 |
| --- | --- |
| 你使用 Claude Code，想获得完整、托管、随发布更新的集合 | `claude plugins install mattpocock-skills` |
| 你使用 Codex 或其他兼容 harness，或在 Claude Code 中只想选一部分、想编辑协议 | `npx skills@latest add mattpocock/skills` |
| 你正在维护这个仓库的本地 checkout | [`scripts/link-skills.sh`](../../scripts/link-skills.sh)，仅限维护者开发环境 |

不要在同一个 Claude Code harness 中同时保留 plugin 和同名的 `npx skills` 副本。前者是上游托管的整包；后者是当前项目拥有的普通文件。混装只会造成重复与更新责任不清。

## 安装后的第二步

如果你要使用工程流程，而不只是单独运行某个无状态工具，在目标 repo 中运行一次：

```text
/setup-matt-pocock-skills
```

它会确定 issue tracker、triage 标签与领域文档位置。它是**项目初始化**，不是第三种安装方式。选择 `npx skills` 时，记得把它和你需要的工程入口一起选中。

## 不要寻找固定的“核心七个”

最小集合取决于你要进入哪条路：

| 你现在要做的事 | 从哪里开始 |
| --- | --- |
| 先把一个代码库中的想法想清楚 | `/grill-with-docs`，并带上 `/grilling`、`/domain-modeling` |
| 按 spec 或 ticket 实现 | `/implement`，并带上 `/tdd`、`/code-review` |
| 诊断难 bug | `/diagnosing-bugs` |
| 处理外部 issue 或 PR | `/triage`，并先完成 setup |
| 不确定该走哪条路 | `/ask-matt` |

用 `npx skills` 时，按这张表选入口及它的依赖；完整关系见 [01](../01_how-to-install-only-some-skills/dependencies.md)。想把整套工程系统作为一个整体使用，读 [05](../05_comprehensive-install-for-serious-engineers/answer.md)。

## 继续阅读

- [为什么安装、所有权和初始化是三件事](./why-this-works.md)
- [选择性安装与依赖](../01_how-to-install-only-some-skills/answer.md)
- [完整工程工作流](../05_comprehensive-install-for-serious-engineers/answer.md)
- [根目录的安装命令](../../README.md)
