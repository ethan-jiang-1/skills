# 到底应该怎样安装这套 skill？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [安装与分发](../../_digest/system/installation.md)

## 直接回答

**先看你的 harness 能不能自动更新，再选路线。2026-10（v1.3.2）之后，托管路线不止 Claude Code 一条：**

| 你的情况 | 推荐路线 |
| --- | --- |
| 用 Claude Code | `claude plugin install mattpocock-skills@claude-plugins-official`（官方 marketplace，自带，默认自动更新） |
| 用 Codex | `codex plugin marketplace add mattpocock/skills`，再 `codex plugin add mattpocock-skills@mattpocock`（启动时自动更新） |
| 用 Copilot CLI | `copilot plugin marketplace add mattpocock/skills`，再 `copilot plugin install mattpocock-skills@mattpocock`，并在 `~/.copilot/settings.json` 打开 `autoUpdate`（一次性 opt-in） |
| 用 VS Code | 命令面板 **Chat: Install Plugin From Source**，输入 `https://github.com/mattpocock/skills`（每日更新） |
| 用 Gemini CLI | `gemini skills install https://github.com/mattpocock/skills.git --path skills/engineering`（productivity 同理；复制安装，手动重跑） |
| 其他 harness，或想在项目级编辑、fork、精选 skill | `npx skills@latest add mattpocock/skills -a <agent>`（文件复制到项目，你拥有它们，手动更新） |

不要在同一套 harness 里混装——每条 skill 会出现两遍。托管路线是只读整包（订阅式），复制安装把文件交给你（可编辑）。**判断优先级：先看能不能自动更新，再看所有权。**

### 安装后的第二步

如果你要使用工程流程，而不只是单独运行某个无状态工具，在目标 repo 中运行一次：

```text
/setup-matt-pocock-skills
```

它会确定 issue tracker、triage 标签与领域文档位置，并确认 tracker 的 remote 真的可达、补建缺失的标签。它是**项目初始化**，不是第三种安装方式。走复制安装时，记得把它和你需要的工程入口一起选中。

### 不要寻找固定的"核心七个"

最小集合取决于你要进入哪条路：

| 你现在要做的事 | 从哪里开始 |
| --- | --- |
| 先把一个代码库中的想法想清楚 | `/grill-with-docs`，并带上 `/grilling`、`/domain-modeling` |
| 按 spec 或 ticket 实现 | `/implement`，并带上 `/tdd`、`/code-review` |
| 诊断难 bug | `/diagnosing-bugs` |
| 处理外部 issue 或 PR | `/triage`，并先完成 setup |
| 不确定该走哪条路 | `/ask-matt` |

托管路线发布的是整套集合，不需要选；走复制安装时，按这张表选入口及它的依赖，完整关系见 [01](../01_how-to-install-only-some-skills/dependencies.md)。想把整套工程系统作为一个整体使用，读 [05](../05_comprehensive-install-for-serious-engineers/answer.md)。

## 继续阅读

- [为什么安装、所有权和初始化是三件事](./why-this-works.md)
- [选择性安装与依赖](../01_how-to-install-only-some-skills/answer.md)
- [完整工程工作流](../05_comprehensive-install-for-serious-engineers/answer.md)
