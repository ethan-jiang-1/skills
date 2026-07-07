# 补充：社区讨论和已知问题

## GitHub Issues

- **[anthropics/claude-code#42650](https://github.com/anthropics/claude-code/issues/42650)** — Feature request: deferred skill discovery。目前 50-100+ skill entry 被注入到**每条消息**中。建议只注入 skill name，description 按需查询。
- **[anthropics/claude-code#28660](https://github.com/anthropics/claude-code/issues/28660)** — Skill injection 是 O(n) per tool call，100+ skill 时 ~25K tokens per tool response，"unusable"。

这说明 skill 数量膨胀确实是一个已知问题——只是在这个 repo 的规模（9 个 model-invoked）下还不严重。

## 社区工具

有人已经做了工具来解决这个问题：

- **[Claude Context Governor](https://github.com/TribalHouse/claude-context-governor)** — 把 skill 分 active/inactive 目录，按需切换。声称 81% context 节省。
- **[MCP Mode](https://www.npmjs.com/package/mcp-mode)** — skill schema 只在需要时加载。实测节省 66,000+ tokens。

## Matt Pocock 本人的立场

来自 `agent-rules-books` 的 USAGE.md：

> "Prefer scoped, on-demand, or retrieval-based loading over global loading."

他定义了 "smart zone"（~120K tokens）——虽然 Claude 宣传 100 万 token 窗口，但真正的"聪明工作区"大约只有 12 万。超过这个阈值，模型注意力分散，推理质量下降。

他的建议：
1. 用 **mini/nano 版本** 控制每个 skill 的 token 占用
2. 用 **`/handoff`** 在上下文膨胀时分流到新 session
3. skill 保持**小而可组合**——需要时组合，不是全量激活

## 所以选择性安装确实是答案

社区的共识：**不要全装**。按需选择、按项目 scope、用 invocation 模式控制 context 开销。这套 skill 的 user-invoked 为主的设计本身就是这个哲学的实践。

Sources:
- [Claude Code docs on large codebases](https://code.claude.com/docs/zh-CN/large-codebases)
- [Matt Pocock: handoff mechanism](https://www.aihero.dev/skills-handoff)
- [告别 AI 制造的"代码泥球"：Matt Pocock 工程师级 Agent Skills 架构全解析](https://cloud.tencent.com.cn/developer/article/2666153)
