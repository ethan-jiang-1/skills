# 补充：skill 发现机制

## 就是扫目录

Agent 启动时扫描特定的 skill 目录，找到所有含 `SKILL.md` 的子目录。每个 `SKILL.md` 的 `name` 自动注册为 slash command。

不需要：
- 改 settings.json
- 注册到某个 registry
- 运行安装脚本
- 重启 agent（Claude Code 会 watch skill 目录，新文件/修改会热更新）

## 不同 agent 扫不同目录

这就是你说的"特殊处理"的来源——不是因为 skill 需要配置，而是因为每个 agent 有自己的目录：

| Agent | 项目级目录 | 全局目录 |
|---|---|---|
| **Claude Code** | `.claude/skills/` | `~/.claude/skills/` |
| **OpenAI Codex** | `.codex/skills/` | `~/.agents/skills/`（见下） |
| **GitHub Copilot** | `.github/skills/` | — |
| **Cursor** | `.cursor/skills/` | — |
| **Warp** | 多种目录都扫 | 同项目级 |
| **Zed** | `.agents/skills/` | `~/.agents/skills/` |

## `~/.agents/skills/` 是 Agent Skills 标准的通用路径

这个 repo 的 `link-skills.sh` 同时链接到 `~/.claude/skills/` 和 `~/.agents/skills/`，脚本注释写明两个路径各自给谁用：

> `~/.claude/skills` — Claude Code
> `~/.agents/skills` — Codex and other Agent-Skills-standard harnesses

这是**这个 repo 对标准路径的立场**（脚本注释如此）——它把 `~/.agents/skills/` 视为 Codex 和其他遵循 Agent Skills 标准的 agent 的通用全局路径。Codex 实际扫哪些目录以它自己的文档为准。不同 agent 的发现目录可能有差异，详见各 agent 文档。

## 所以你说的"特殊处理"

如果你用的 agent 不是 Claude Code，可能需要把 skill 拷到那个 agent 对应的目录。但这是 agent 之间的差异，不是 skill 需要特殊配置。同一个 `SKILL.md` 文件，放到哪个 agent 的目录下，就能在哪个 agent 里用——格式是标准化的。
