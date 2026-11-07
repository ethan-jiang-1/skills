# 这套 skill 上游更新了，我本地怎么跟上？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [本机全局安装策略](./personal-global-setup.md) · [`scripts/link-skills.sh`](../../scripts/link-skills.sh)

> Codex 或 Claude Code 里出现同名 skill、旧名/断链 skill、`$name` 选不中，或项目里同时有 `.agents`、`.claude`、`.codex` 目录时，先读[通用手工清理 Codex / Claude Code 的重复与旧 skill](./repair-codex-and-claude-code-skills.md)。本目录刻意不提供自动迁移脚本：这类问题必须先建立完整 scope map，再逐项清理。

## 先确认你走的是哪条路

2026-10（v1.3.2）之后，公开路线按「能否自我更新」分成两类，另外还有维护者专用的 checkout symlink。更新机制完全不同，**先找到自己的那条路，再按它的方式更新**。

| 路线 | 怎么装的 | 更新方式 | 谁拥有文件 |
|---|---|---|---|
| Claude Code 官方 marketplace | `claude plugin install mattpocock-skills@claude-plugins-official` | **自动**（默认） | 上游，托管只读 |
| Codex，本仓库 marketplace | `codex plugin marketplace add mattpocock/skills` + `codex plugin add mattpocock-skills@mattpocock` | **自动**（启动时） | 上游，托管只读 |
| Copilot CLI，本仓库 marketplace | `copilot plugin marketplace add mattpocock/skills` + `copilot plugin install mattpocock-skills@mattpocock`，再在 `~/.copilot/settings.json` 打开 `autoUpdate` | **自动**（一次性 opt-in 后） | 上游，托管只读 |
| VS Code | 命令面板 **Chat: Install Plugin From Source**，输入仓库 URL | **自动**（每日） | 上游，托管只读 |
| Gemini CLI | `gemini skills install https://github.com/mattpocock/skills.git --path skills/engineering`（productivity 同理） | **手动**：重跑命令 | 复制到本地的文件 |
| 其他 agent / 想编辑或选子集 | `npx skills@latest add mattpocock/skills -a <agent>` | **手动**：`npx skills@latest update`，再 `add` 取新 skill | **你**（项目里的普通文件） |
| 本地 checkout + symlink（仅维护者） | `bash scripts/link-skills.sh` | **手动**：`git pull` / merge 后重跑 | checkout 拥有者 |

**不要在同一套 harness 里混装**：托管路线 + 同名的复制文件会让每个 skill 出现两次；plugin + 同名 symlink 同理。

**本机策略（2026-09-22 起）：全部走 skills.sh 的用户级全局形态。** 全局层由官方 skills CLI 管理——canonical 实体在 `~/.agents/skills`（安装器所有），Claude Code 与 PI 走 symlink，Codex 与 DSH 原生读 canonical；完整的架构、更新程序与不变量见[本机全局安装与更新策略](./personal-global-setup.md)。项目和任意深度子目录仍不得把共享 skill 重装为 local copy；plugin 不装（会与本层同名双宿主）。

---

## 方式一：托管路线（自动更新）

### Claude Code

```bash
claude plugin install mattpocock-skills@claude-plugins-official
```

或在 session 内：

```text
/plugin install mattpocock-skills@claude-plugins-official
```

Claude Code 自带官方 marketplace，不需要先 `marketplace add`。**更新不需要做任何事**：官方 marketplace 的 plugin 默认启用 auto-update，上游发布新版本时自动拉取。

确认版本：

```text
/plugin list
```

### Codex

```bash
codex plugin marketplace add mattpocock/skills
codex plugin add mattpocock-skills@mattpocock
```

`marketplace add` 只需一次。之后 **Codex 启动时检查更新**，本仓库 marketplace 指向新的 `plugin.json` 版本时会重装。Codex 会丢弃 symlink，所以它读的是 marketplace 安装出的实体副本。

### Copilot CLI

```bash
copilot plugin marketplace add mattpocock/skills
copilot plugin install mattpocock-skills@mattpocock
```

然后在 `~/.copilot/settings.json` 加一次：

```json
{
  "extraKnownMarketplaces": {
    "mattpocock": {
      "source": { "source": "github", "repo": "mattpocock/skills" },
      "autoUpdate": true
    }
  }
}
```

没有这一步，Copilot 也能用，但不会自动更新。

### VS Code

命令面板运行 **Chat: Install Plugin From Source**，输入 `https://github.com/mattpocock/skills`。它每日检查更新。

### 托管路线的约束

- 不能选子集——marketplace 发布的是全部 promoted skill。
- 文件是只读的——不能编辑 skill 协议。想改就用方式二。
- 更新时机由 marketplace 看到新 `plugin.json` 版本决定，不是 tag 一打就到位；不要期待“立刻”。

---

## 方式二：手动复制（Gemini CLI / skills.sh）

### Gemini CLI

```bash
gemini skills install https://github.com/mattpocock/skills.git --path skills/engineering
gemini skills install https://github.com/mattpocock/skills.git --path skills/productivity
```

这是复制安装，**更新要重跑这两条命令**。Gemini 要变成托管路线需要一个 flat `skills/<name>/` 布局，目前没有做。

### skills.sh（其他 agent，或想编辑、选子集）

```bash
npx skills@latest add mattpocock/skills -a <agent>
```

省略 `-a` 会让安装器问你。安装器让你选择装哪些 skill、装到哪个 agent；文件复制进项目目录后就是**你的文件**，可以编辑、只装一部分、决定何时更新。

装单个 skill：

```bash
npx skills@latest add mattpocock/skills --skill=<name>
```

更新：

```bash
npx skills@latest update
```

或更新单个：

```bash
npx skills@latest update <name>
```

更新是**手动的**——不运行就不会变。上游发了新版之后，自己决定什么时候跟进；新加入的 skill 需要再跑一次 `add` 才会出现。

### 这条路的约束

- 文件和项目代码一起提交——更新是项目级决策，不是全局开关。
- 它仍是唯一能**选子集**、能**编辑**、能覆盖未验证 harness（Auggie、Droid、Qwen、Goose 等）的路线。
- 在 Claude Code 中不要和 plugin 混装（同名 skill 会重复）。

当一个项目同时需要 Codex 和 Claude Code 时，安装时明确选择这两个 agent，并选择 **Symlink** 安装方式：`.agents/skills/` 是 canonical copy，`.claude/skills/` 应是它的入口链接。`skills-lock.json` 只记录来源和 hash，不能自己消除历史 copy 或判断父/子项目哪个 lock 应拥有同一套 skill。当前 `experimental_install` 只从当前目录的 lock 恢复 universal `.agents/skills/`，不是跨 harness 的去重或修复命令；具体检查和人工恢复步骤见[手工清理手册](./repair-codex-and-claude-code-skills.md)。

这段只描述**刻意选择方式二**时的行为。它不适用于本机的全局 owner 策略：这里不能在项目中运行该安装步骤，因为它会重新生成 local copy 和 lock。

---

## 方式三：本地 checkout + symlink

如果 clone 了这个仓库并用 symlink 让 harness 直接读 checkout 中的 skill 文件——checkout 变动立刻被 harness 看见，不需要"安装"或"更新"命令。代价是 checkout 切到不兼容分支时所有 symlink 都受影响。

这条路径涉及**两层**：全局层（所有 session 共享）和项目层（单个项目的历史残留）。

### 第一步：刷新全局 symlink 层

```bash
bash <checkout>/scripts/link-skills.sh
```

`<checkout>` 是仓库 clone 的绝对路径，如 `~/code/skills`。

脚本遍历 checkout 中的 `engineering/`、`productivity/` 和 `in-progress/` 三个 bucket（`deprecated/` 与 `misc/` 都被排除，2026-09 #1025 起），在 `~/.claude/skills` 和 `~/.agents/skills` 下为每个 skill 建 symlink。

**它做什么：**

1. **新增**：新 skill → 新 symlink。
2. **覆盖**：已存在但指向旧位置的 symlink → 替换。
3. **不删旧**：改名或删除的 skill 的旧 symlink 会残留——脚本只管建和换，不管删。

**何时运行：** 每次 `git pull`、`git merge upstream/main` 或切换分支后。

### 第二步：清理改名或删除 skill 的残留

`link-skills.sh` 留下的旧 symlink 需要手动处理。比如 `writing-great-skills` 改名为 `writing-for-agents` 后，全局层会同时存在两个 symlink，甚至旧 symlink 已经断开。

不要用 `rm -rf` 清这些项，也不要把旧名字链接到新 skill。按[通用手工清理手册](./repair-codex-and-claude-code-skills.md)先建立 scope map：它会把全局旧名、任意深度子目录里的旧 copy、旧 lock 和断链都纳入备份、移走、local symlink 与人工验收流程。旧名字应从所有 Codex / Claude Code root 中消失，只保留新名字的全局 canonical source。

### 第三步：处理所有旧项目副本

如果早期把 skill 直接复制到了项目根目录、任意深度的子目录、`.agents/skills`、`.codex/skills` 或 `.claude/skills`，这些副本不会随全局层自动更新。它们需要和改名、删除的旧 skill 一起清理。

对 Codex / Claude Code 的重复、旧名或 nested lock，使用[通用手工清理手册](./repair-codex-and-claude-code-skills.md)。本目录刻意不提供自动迁移脚本，因为它无法可靠覆盖 nested scope、旧 lock、项目自定义 skill 与定制启动器 root。

手册的统一策略是：全局 skill 是唯一 owner；本地需要 entry 时只能创建指向全局 canonical source 的 symlink；项目和子目录不能重新安装 copy，也不能保留会把旧 copy 装回来的 lock。

### 这条路的约束

- checkout 是唯一编辑点——改 checkout 就改了所有通过 symlink 使用的 skill。
- checkout 路径变化 → 所有 symlink 断裂 → 重跑 `link-skills.sh`。
- checkout 切到不兼容分支 → 全局 skill 行为跟着变——不像 plugin 有版本隔离。
- 不适合在多台机器间共享——每台机器需要自己的 checkout。

---

## 不知道自己走的是哪条路？

回想是怎么装的：

| 运行过的命令 | 走的是 |
|---|---|
| `claude plugin install mattpocock-skills@claude-plugins-official` | 方式一（Claude Code） |
| `/plugin install mattpocock-skills@claude-plugins-official` | 方式一（Claude Code） |
| `codex plugin add mattpocock-skills@mattpocock` | 方式一（Codex） |
| `copilot plugin install mattpocock-skills@mattpocock` | 方式一（Copilot CLI） |
| Chat: Install Plugin From Source | 方式一（VS Code） |
| `gemini skills install ... --path skills/...` | 方式二（Gemini CLI） |
| `npx skills@latest add mattpocock/skills` | 方式二（skills.sh） |
| `bash scripts/link-skills.sh` 或手动建了 symlink | 方式三 |
| 不记得了——但 `~/.agents/skills/ask-matt` 是**实体目录**且内容与上游 HEAD 一致 | 方式二（用户级全局形态） |
| 不记得了——但 `~/.claude/skills/ask-matt` 是指向 `~/.agents/skills` 的 symlink | 方式二或方式三，用 `readlink` 看目标区分：目标是 `~/.agents/skills` 是方式二，目标是某个仓库路径是方式三 |
| 不记得了——但 `/plugin list` 能看到 mattpocock-skills | 方式一（Claude Code） |

还是不确定？看 [04：正确安装方式](../04_the-correct-way-to-install/answer.md)，它会帮先选分发方式。
