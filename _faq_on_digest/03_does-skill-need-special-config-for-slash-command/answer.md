# skill 是否需要额外配置才能出现在命令界面？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [SKILL.md 结构解剖](../../_digest/system/skill-anatomy.md)

## 直接回答

skill 本身不需要为每个 skill 单独注册：`SKILL.md` 提供名称、description 和调用元数据，Codex 还读取同目录的 `agents/openai.yaml`。但是“能否在 `/...` 中输入”“是否有 picker”“扫描哪个目录”“修改后是否立即生效”都属于**harness 的行为**，不能把一个平台的经验写成所有 coding agent 的保证。

对普通使用者，最稳妥的做法是使用支持的安装路径：Claude Code 用 plugin，或通过 `npx skills` 选择目标 agent。安装器负责把文件放到该 harness 预期的位置；如果仍看不到 skill，应查该 harness 当前版本的官方发现与刷新说明。

## 先分清三层

| 层 | 它负责什么 | 不负责什么 |
| --- | --- | --- |
| `SKILL.md` | skill 名称、执行正文、调用身份 | 某个平台的全局安装目录或 UI 形态 |
| `agents/openai.yaml` | Codex 的显示名称、简介与隐式调用策略 | Claude Code 的 plugin 分发 |
| harness / 安装器 | 目录发现、命令 UI、picker、刷新方式 | 重写 skill 的通用协议 |

所以，不同 harness 可能都能使用同一份 `SKILL.md`，但不一定都提供 slash command，也不一定从同一位置扫描文件。

## 排查顺序

1. 确认你选的是目标 harness 的支持安装方式，而不是把目录随意放到另一个工具的路径。
2. 确认 skill 目录中有 `SKILL.md`，名称与希望使用的标识一致。
3. 按当前 harness 文档刷新、重启或检查其 skill 列表；不要假设所有工具都热更新。
4. Codex 相关问题再检查 `agents/openai.yaml`；Claude Code plugin 相关问题再检查 [plugin manifest](../../.claude-plugin/plugin.json)。

维护者的 [`scripts/link-skills.sh`](../../scripts/link-skills.sh) 只是本仓库的本地开发工具，不是给所有平台定义通用全局路径的标准安装器。

## 继续阅读

- [显式调用和模型自主调用怎样分工](./auto-invoke-vs-slash.md)
- [怎样确认一个 harness 能发现 skill](./how-discovery-works.md)
- [安装与分发](../../_digest/system/installation.md)
