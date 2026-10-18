# 安装与分发

## 一句话

这套 skill 有两种分发路径，对应两种所有权模式：Claude Code 官方 marketplace 提供托管整包（订阅式更新），`npx skills` 把可编辑文件装进项目（你拥有它们）。

## 两条路径

| 路径 | 适用 harness | 安装单位 | 文件所有权 | 更新方式 |
|---|---|---|---|---|
| Claude Code 官方 marketplace | Claude Code | 全部 promoted skill | 托管，只读 | 自动 |
| `npx skills@latest` | Codex 及其他兼容 harness | 安装时选择 | 项目中的普通文件，你拥有 | 手动运行 `npx skills@latest update <name>`（单个 skill；整包更新见根 README.md 的 `npx skills update`） |

上游安装文档已收束为这两条——不再在 README 和各个 docs 页面上写三个版本的安装命令。

### 路径一：Claude Code plugin（官方 marketplace）

```bash
claude plugins install mattpocock-skills
```

或在 session 内：

```
/plugin install mattpocock-skills
```

这个 skill 集合已收录在 Claude Code 的**官方 marketplace**（`anthropics/claude-plugins-official`）中——每个 Claude Code 安装都自带这个 marketplace，不需要先添加。官方 marketplace 的 plugin 默认启用自动更新，所以更新会**自动到达**。

整包安装，整包更新。你是订阅者——不编辑文件，不选择子集。

### 路径二：`npx skills`（文件安装器）

```bash
npx skills@latest add mattpocock/skills
```

安装器让你选择安装哪些 skill 以及目标 agent。文件复制进项目目录后就是**你的文件**——你可以编辑、fork、只装一部分、决定何时更新。

Codex 目前通过这条路径安装；仓库没有发布原生 Codex plugin（见 [ADR 0002](../../.agents/adr/0002-ship-as-a-claude-code-plugin.md)）。

> 在同一个 Claude Code harness 中不要两条都装——每条 skill 会出现两遍。plugin 是托管只读包，`npx skills` 是你拥有的项目文件。选一条。

## 安装之后还要做什么

分发只解决"harness 能发现 skill"。第一次在一个 repo 中使用 engineering flow 前，还要运行一次：

```text
/setup-matt-pocock-skills
```

它配置 issue tracker、triage label 和文档位置。这是项目初始化，不是分发机制。

## 共同契约与平台差异

两种机制最终都要让 harness 发现一个包含 `SKILL.md` 的 skill 目录，但具体安装位置、扫描方式和附加元数据由 harness 决定。

- `SKILL.md` 定义名称、调用元数据和执行正文。
- `agents/openai.yaml` 提供 Codex 的界面与调用策略元数据。
- Claude Code plugin 还通过 manifest 明确声明分发哪些目录。

跨 harness 的共同点是**skill 目录契约**，不是"所有平台都扫描同一个固定目录"。

## Manifest 与版本同步

- `.claude-plugin/plugin.json` 的 `skills` 数组明确列出 plugin 分发的 promoted skill。
- `.claude-plugin/marketplace.json` 让这个 repo 成为只包含该 plugin 的自托管 marketplace（fallback，官方 listing 已替代它，仅保留给直接安装 fork 或未发布 commit 的场景，**不对用户文档化**）。
- 发布时新增 `scripts/sync-plugin-version.mjs` 自动从 `package.json` 同步 plugin.json 的版本号——Claude Code 用 plugin version 判断已安装用户何时看到更新。

## 关键洞察

1. **分发与配置是两层。** 安装让 harness 看见 skill；`setup-matt-pocock-skills` 让工程 skill 看懂当前项目的约定。
2. **plugin 与文件安装器的核心差异是所有权。** 前者不让你编辑（订阅模式），后者把文件交给你（fork 模式）。这不是两个不同质量的安装——是两种不同哲学。
3. **版本自动同步消除了一个手动 bug 源。** 以前 plugin.json 版本和 package.json 是手动的——忘了同步就让用户看不到更新。现在 release workflow 自动做。
4. **官方 marketplace 让"更新自动到达"成为一个真实的主张。** 不是因为系统承诺了什么，而是因为 Claude Code 的官方 marketplace 默认行为就是 auto-update。
