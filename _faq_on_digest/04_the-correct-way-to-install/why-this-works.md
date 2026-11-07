# 为什么安装、所有权和初始化是三件事？

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [安装与分发](../../_digest/system/installation.md)

关于“正确安装”的争论常常把三个独立问题混成一个：

| 问题 | 可选答案 | 它决定什么 |
| --- | --- | --- |
| 如何分发？ | 托管 marketplace（Claude Code 官方 / 本仓库）或复制安装（Gemini CLI / `npx skills`） | skill 怎样进入目标 harness，以及能不能自动更新 |
| 谁拥有文件？ | 上游托管或当前项目可编辑 | 谁决定修改与更新节奏 |
| 项目如何初始化？ | 运行或不运行 `/setup-matt-pocock-skills` | 工程流程如何找到 tracker、标签和文档约定 |

托管 marketplace 和复制安装是两类分发机制。选择性安装和定制不是额外的第三、第四种机制，它们是复制安装把所有权交给项目之后自然拥有的能力。

分发现在按**能不能自动更新**分成两类：Claude Code、Codex、Copilot CLI、VS Code 能从 marketplace 自我更新；Gemini 和 skills.sh 是复制安装，需要你主动重跑。

`/setup-matt-pocock-skills` 又在另一层：它不负责把目录放进 harness，而是让多个工程 skill 对当前 repo 的协作约定达成一致。把这层漏掉时，问题通常表现为“skill 明明安装了，却不知道该把 ticket、标签或领域文档放在哪里”。

## 为什么不提供一份永恒的分层名单

固定的“每天七个、之后十二个”清单看起来易记，但同时隐含了两条不可靠的假设：每个工程师的工作流一样，且 skill 数量与调用关系永远不变。真正稳定的是从任务入口开始、补齐其可复用协议和项目前提的方式。

完整托管路线适合把这种选择交给一套统一集合；复制安装适合让项目按实际流程裁剪。两种方式都可以严肃地做工程，区别是更新能力、所有权和变更节奏，不是“专业”与“轻量”的等级。

进一步的系统解释见 [安装与分发](../../_digest/system/installation.md)，完整的工作流地图见 [05](../05_comprehensive-install-for-serious-engineers/the-full-workflow.md)。
