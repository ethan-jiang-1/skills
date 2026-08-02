# 安装与分发

## 一句话

这套 skill 有两种分发机制：Claude Code plugin 提供托管的整包订阅，`npx skills` 把选中的 skill 作为普通文件安装到项目。所谓“选择性安装”和“fork 后修改”是 `npx skills` 的两种使用方式，不是第三种分发机制。

## 先分清两个问题

“怎么安装”经常混在一起讨论，但实际包含两个正交问题：

1. **分发机制**：skill 通过 plugin 还是文件安装器进入 harness？
2. **所有权模式**：文件由上游托管更新，还是由使用者拥有和修改？

| 分发机制 | 适用 harness | 安装单位 | 文件所有权 | 更新方式 |
|---|---|---|---|---|
| Claude Code plugin | Claude Code | 全部 promoted skill | plugin 托管，按订阅使用 | 发布新 plugin version 后更新 |
| `npx skills` | Codex、Claude Code 和其他兼容 harness | 可选择单个 skill | 项目中的普通文件，由使用者拥有 | 使用者决定何时运行 `npx skills update` |

这张表解释了为什么“tinkerer”不是第三条技术路径：它仍使用 `npx skills`，只是安装后主动修改自己拥有的文件。

## 机制一：Claude Code plugin

```bash
claude plugins install mattpocock-skills
```

也可以在 Claude Code session 中运行：

```text
/plugin install mattpocock-skills
```

plugin 从 Claude Code 的 marketplace 安装，分发 `engineering/` 和 `productivity/` 中的全部 promoted skill。它适合希望整包使用并跟随上游发布的人。

## 机制二：`npx skills`

```bash
npx skills@latest add mattpocock/skills
```

安装器让使用者选择 skill 和目标 agent。工程流程依赖项目级配置，因此选择工程 skill 时应同时安装 `setup-matt-pocock-skills`。

安装后的 skill 是项目中的普通文件：

- 只想使用其中一部分时，选择需要的 skill。
- 想按团队习惯调整协议时，直接修改或 fork 这些文件。
- 想接收上游变化时，由使用者决定何时运行 `npx skills update`。

Codex 目前通过这条机制安装；仓库没有发布原生 Codex plugin。原因见 [ADR 0002](../../.agents/adr/0002-ship-as-a-claude-code-plugin.md)。

> 在 Claude Code 中应在 plugin 与 `npx skills` 之间选择一种。两者同时安装会让同名 skill 重复出现。

## 安装之后还要做什么

分发只解决“harness 能发现 skill”。第一次在一个 repo 中使用 engineering flow 前，还要运行一次：

```text
/setup-matt-pocock-skills
```

它配置 issue tracker、triage label 和文档位置。这是项目初始化，不是 skill 的分发机制；把两者分开，才能判断问题出在“skill 没安装”还是“项目约定没配置”。

## 共同契约与平台差异

两种机制最终都要让 harness 发现一个包含 `SKILL.md` 的 skill 目录，但具体安装位置、扫描方式和附加元数据由 harness 决定。

- `SKILL.md` 定义名称、调用元数据和执行正文。
- `agents/openai.yaml` 提供 Codex 的界面与调用策略元数据。
- Claude Code plugin 还通过 manifest 明确声明要分发哪些目录。

因此，跨 harness 的共同点是 **skill 目录契约**，不是“所有平台都扫描同一个固定目录”。

## Manifest 的职责

- [`.claude-plugin/plugin.json`](../../.claude-plugin/plugin.json) 的 `skills` 数组明确列出 plugin 分发的 promoted skill；非 promoted bucket 不进入该数组。
- [`.claude-plugin/marketplace.json`](../../.claude-plugin/marketplace.json) 让这个 repo 成为只包含该 plugin 的 marketplace。
- 发布时，`plugin.json` 与 `package.json` 的版本应保持一致。Claude Code 使用 plugin version 判断已安装用户何时看到更新。

这里描述的是仓库约束，不硬编码某个易过期的版本号。

## 维护者的本地链接脚本

`scripts/link-skills.sh` 是仓库维护工具，不是受支持的用户安装器。它把除 `deprecated/` 外的 skill 逐个 symlink 到 `~/.claude/skills` 和 `~/.agents/skills`，让本地 checkout 的修改立即被 harness 看到。

这条路径服务仓库开发，与公开分发的 promoted 边界不同，不能用来推断 plugin 实际包含哪些 skill。

## 关键洞察

1. **分发与配置是两层。** 安装让 harness 看见 skill；`setup-matt-pocock-skills` 让工程 skill 看懂当前项目的约定。
2. **plugin 与文件安装器的核心差异是所有权。** 前者由发布者维护整包，后者把可编辑副本交给使用者。
3. **选择性安装与定制不是两种安装技术。** 它们都是文件所有权带来的能力。
4. **promoted 是发布边界。** 一个 skill 在文件系统中可运行，不代表它属于 plugin 承诺支持的集合。
