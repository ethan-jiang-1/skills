# A

**不需要特殊配置。目录放对位置就自动生效。**

`SKILL.md` 的 `name` 字段直接变成 slash command——`name: grill-me` 就是 `/grill-me`。没有注册步骤、不需要改 settings.json、不需要装插件。

**一个伴随说明**：现在每个 skill 还带一个 `agents/openai.yaml`（Codex 元数据）——`interface.display_name` 是 Codex skill picker 里显示的名字，user-invoked 的还有 `policy.allow_implicit_invocation: false`。这是给 Codex 用的，和 Claude Code 的 slash command 无关；两边是独立的 harness 配置，保持同步即可。

这是 Agent Skills 开放标准（Linux Foundation 下属 Agentic AI Foundation）的设计意图——skill 是自描述的文件，agent 启动时扫描发现目录，自动注册为 slash command。

这个 repo 的 `link-skills.sh` 只做一件事：建 symlink。连到 `~/.claude/skills/`（给 Claude Code）和 `~/.agents/skills/`（给 Codex 和其他遵循 Agent Skills 标准的 agent）。没有任何其他配置操作。注意它是**维护者的 dev 工具**（仓库注释明确说 "dev-only, for maintainers"），不是面向用户的官方安装器——普通用户装 skill 走 `claude plugins install` 或 `npx skills add` 更合适。

**但是**：不同 agent 扫描的目录不同。放错目录就看不到。详见补充文件。
