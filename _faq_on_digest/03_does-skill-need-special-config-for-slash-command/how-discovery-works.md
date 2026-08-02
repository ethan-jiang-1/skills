# 怎样确认一个 harness 能发现 skill？

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [安装与分发](../../_digest/system/installation.md)

跨平台的共同点是一个 skill 目录包含 `SKILL.md`；平台差异在于目录、安装器、UI 和刷新时机。不要从某个 agent 的目录约定推导另一个 agent 的行为。

## 推荐路径

1. **先选分发方式。** Claude Code 的完整托管集合使用 plugin；要选择 skill、目标 agent 或修改文件时使用 `npx skills`。
2. **让安装器选择目标。** 不要把 Claude Code 的目录、Codex 的元数据或其他工具的安装位置混为一谈。
3. **用目标 harness 验证。** 查看它的命令列表、skill picker 或诊断输出，并按官方文档处理刷新或重启。
4. **只在维护仓库时使用链接脚本。** [`scripts/link-skills.sh`](../../scripts/link-skills.sh) 把本 checkout 链接到维护者本机的 Claude/Codex 相关目录；它说明本仓库的开发环境，不说明所有 Agent Skills 兼容工具的全局规则。

## 元数据应该怎样读

| 文件 | 当前仓库中的作用 |
| --- | --- |
| `SKILL.md` | 名称、description、正文，以及 Claude Code 的调用身份 frontmatter。 |
| `agents/openai.yaml` | Codex skill picker 的展示信息，以及 user-invoked skill 的隐式调用限制。 |
| `.claude-plugin/plugin.json` | Claude Code plugin 明确分发哪些 promoted skill。 |

若某个工具不支持 slash command，这不表示 skill 没安装；它可能用 picker、自然语言匹配或另一种调用表面。反过来，目录中有一个看似正确的 `SKILL.md` 也不保证该工具已经扫描到它。当前行为以该工具的官方文档和实际安装结果为准。
