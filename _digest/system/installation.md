# 安装机制

## 一句话

从"往 `~/.claude/skills/` 放 symlink"演变成了**两条哲学、三种路径**：Claude Code 走**订阅式插件**（托管整包、自动更新），Codex 和其他 agent 走 **`npx skills` 可选安装**（编辑式、可 fork）。底层机制没变——都是往正确的目录放一个含 `SKILL.md` 的目录——但分发方式分叉了。

## 三条路径

### 路径 1：Claude Code 插件（订阅式）

```bash
claude plugins install mattpocock-skills
# 或在 session 里：/plugin install mattpocock-skills
```

它在 Claude Code 的官方 marketplace 里，无需先添加任何源，**更新自动到达**。装的是**整包**——全部 22 个 promoted skill，作为一个托管、只读的 bundle。这是"订阅"哲学：你 subscribe 而不是 fork。

### 路径 2：`npx skills`（可选安装）

```bash
npx skills@latest add mattpocock/skills
```

给 Codex 和其他 agent 用。会弹选择器让你**勾选要哪些 skill**、装到哪些 agent 上。确保 `setup-matt-pocock-skills` 在勾选列表里（它是体系的根依赖）。原生 Codex 插件在 roadmap 上（见 `.agents/adr/0002`）。

### 路径 3：tinkerer（编辑式）

```bash
npx skills@latest add mattpocock/skills
# 但目的是 fork 和编辑
```

同一个命令，但姿势不同：它把 skill 作为**普通文件**写进你的 repo——你可以改、可以 fork。`npx skills update` 可以拉上游的最新变更。这是"fork"哲学：你拥有这些文件。

> **别两条都装**——会得到每个 skill 两遍。Claude Code 插件（订阅整包）和 `npx skills`（编辑式）二选一。

## 底层机制（三条路径共享）

无论哪条路径，本质都一样：Claude Code 启动时扫描 skill 目录，找到所有含 `SKILL.md` 的子目录。它不在乎目录是 symlink、是拷的、还是插件装的——只要有一个合法的 `SKILL.md` 就是有效的 skill。

## plugin.json / marketplace.json 的角色

```json
{
  "name": "mattpocock-skills",
  "version": "1.2.0",
  "skills": ["./skills/engineering/ask-matt", "./skills/productivity/grill-me", ...]
}
```

- **`plugin.json` 的 `skills` 数组** = 插件恰好分发的那组 promoted skill（engineering + productivity 全部）。
- **`marketplace.json`** = 让这个 repo 自托管成一个 Claude Code marketplace（名字 `mattpocock`，只列一个插件）。
- **版本**：plugin.json 的 `version` 与 package.json 同步——Claude 用插件 version 决定已安装用户什么时候看到更新。
- `misc/`、`personal/`、`in-progress/`、`deprecated/` 里的 skill 不在插件里——不是不能工作，只是不被 promoted。手动放过去照样能用。

## 本仓库自己的安装脚本

`scripts/link-skills.sh` 是**维护者专用**的 dev 工具：把 repo 里所有 skill 一次性 symlink 进 `~/.claude/skills` 和 `~/.agents/skills`。每个条目是指向本 repo 的 symlink，所以 `git pull` 后已安装的 skill 保持最新——适合 fork 了这个 repo 的人。

## 版本化与更新

上游从这次同步开始用 changeset 正式发版（v1.0.0 / v1.0.1 / v1.1.0），`CHANGELOG.md` 记录每版变更。版本标签和 plugin version 是"我什么时候能看到更新"的机制。

## 关键洞察

1. **"安装"这个词仍然太重了**。没有依赖解析、没有编译构建。就是在正确的位置放正确的文件。插件路径只是把"放文件"这个动作托管给了 Claude Code 自己。
2. **两条哲学的分歧点在于"谁拥有文件"**。订阅式 = Claude 管理、只读、自动更新；fork 式 = 你拥有、可编辑、手动更新。这不是技术差异，是所有权差异。
3. **`npx skills` CLI 的价值不在技术上，在发现上**——它让你不需要手动去 GitHub 找 repo、不需要知道目录结构。但这一切手动做也完全没问题。
4. **AGENTS.md 变成了 CLAUDE.md 的 symlink**——一套约定文档同时服务 Claude 和 Codex，这与"双 harness 分发"（每个 skill 都有 agents/openai.yaml）是同一件事的两面。
