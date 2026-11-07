# 完整集合和选择性安装不是能力等级

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [正确安装方式](../04_the-correct-way-to-install/answer.md)

“完整”和“最小”回答的是不同问题。完整集合强调由上游维护的一致工作流；选择性安装强调当前项目拥有一个更小、可编辑的能力集合。两者都可以覆盖严肃工程，只是所有权与使用范围不同。

| 维度 | 完整 promoted 集合 | 选择性文件集合 |
| --- | --- | --- |
| 常见分发方式 | 托管 marketplace（Claude Code 官方，或 Codex / Copilot / VS Code 用的本仓库 marketplace） | `npx skills` 或 Gemini CLI 的复制安装 |
| 文件所有权 | 上游托管只读 | 项目或团队拥有 |
| 更新节奏 | 自动跟随上游发布（`plugin.json` 版本变化时重装） | 团队决定何时 `npx skills@latest update` / 重跑 `gemini skills install` |
| 适合 | 想使用共同流程、减少维护分叉 | 只用少数路径，或需要改写协议 |
| 不意味着 | 每个任务都调用所有 skill | 只能做简单工作 |

决定是否要完整集合时，问三个问题：

1. 团队是否希望统一使用从 idea 到 ship 的同一套入口、artifact 和 review 约定？
2. 是否愿意把更新节奏交给 plugin，还是必须审阅并维护本地副本？
3. 实际任务是否长期只覆盖几个稳定的独立路径？

无论答案是什么，工程流程中的 `/setup-matt-pocock-skills` 仍是按 repo 进行的初始化，不能因为“装得很全”而跳过；而 `/ask-matt` 仍可在不确定时帮助选择下一条人类入口。
