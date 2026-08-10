# 这套 skill 上游更新了，我本地怎么跟上？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [`scripts/link-skills.sh`](../../scripts/link-skills.sh)

> Codex 或 Claude Code 里出现同名 skill、`$name` 选不中，或项目里同时有 `.agents`、`.claude`、`.codex` 目录时，先读[手工修复 Codex / Claude Code 的重复 skill](./repair-codex-and-claude-code-skills.md)。不要先运行本目录的迁移脚本；它不是这类问题的诊断或去重工具。

## 先确认你走的是哪条路

这套 skill 有三种安装方式，更新机制完全不同。**先找到你的那条路，再按它的方式更新**——混用会制造混乱。

| | 方式一：Claude Code plugin | 方式二：`npx skills` | 方式三：本地 checkout + symlink |
|---|---|---|---|
| 装了什么 | 全部 promoted skill，托管只读包 | 选的 skill，复制为项目文件 | 全部非 deprecated skill，symlink 回 checkout |
| 文件在哪 | Claude Code 内部管理 | `<project>/.claude/skills/` 等 | `~/.claude/skills/`、`~/.agents/skills/`（全局层） |
| 谁拥有文件 | 上游发布者 | **你**（项目里的普通文件） | checkout 拥有者 |
| 如何更新 | **自动**——官方 marketplace 默认 auto-update | **手动**——`npx skills@latest update` | **手动**——`scripts/link-skills.sh` |
| 更新时机 | 上游发新 plugin version 后自动到达 | 决定什么时候运行 update 命令 | 每次 `git pull` 或 merge upstream 后 |
| 适合谁 | 想订阅整套、不想管的 Claude Code 用户 | 想挑选、编辑、fork skill 的用户 | clone 了仓库、需要 checkout 变更立刻生效的人 |

**不要两条都装进同一个 harness。** plugin + 同名的 `npx skills` 副本会让每个 skill 出现两次。plugin + 同名的 symlink 同理。

下面逐个展开。

---

## 方式一：Claude Code plugin

### 安装

```bash
claude plugins install mattpocock-skills
```

或在 session 内：

```
/plugin install mattpocock-skills
```

这个 skill 集合已收录在 Claude Code 的**官方 marketplace**（每个 Claude Code 安装自带，不需要先添加 marketplace）。

### 更新

**不需要做任何事。** 官方 marketplace 的 plugin 默认启用 auto-update。上游发布新版本时，plugin version 变化，Claude Code 自动拉取。

### 确认当前版本

```
/plugin list
```

### 这条路的约束

- 不能选子集——整包安装。
- 文件是只读的——不能编辑 skill 协议。想改就用方式二。
- 只在 Claude Code 中可用。Codex 或其他 harness 走方式二。

---

## 方式二：`npx skills`（文件安装器）

### 安装

```bash
npx skills@latest add mattpocock/skills
```

安装器让你选择装哪些 skill、装到哪个 agent。文件复制进项目目录后就是**你的文件**——可以编辑、只装一部分、决定何时更新。

装单个 skill：

```bash
npx skills@latest add mattpocock/skills --skill=<name>
```

### 更新

```bash
npx skills@latest update
```

或更新单个：

```bash
npx skills@latest update <name>
```

更新是**手动的**——不运行就不会变。上游发了新版之后，自己决定什么时候跟进。

### 这条路的约束

- 文件和项目代码一起提交——更新是项目级决策，不是全局开关。
- Codex 目前通过这条路径安装。
- 在 Claude Code 中不要和 plugin 混装（同名 skill 会重复）。

当一个项目同时需要 Codex 和 Claude Code 时，安装时明确选择这两个 agent，并选择 **Symlink** 安装方式：`.agents/skills/` 是 canonical copy，`.claude/skills/` 应是它的入口链接。 `skills-lock.json` 只记录来源和 hash，不能自己消除历史 copy 或判断父/子项目哪个 lock 应拥有同一套 skill。当前 `experimental_install` 只从当前目录的 lock 恢复 universal `.agents/skills/`，不是跨 harness 的去重或修复命令；具体检查和人工恢复步骤见[修复手册](./repair-codex-and-claude-code-skills.md)。

---

## 方式三：本地 checkout + symlink

如果 clone 了这个仓库并用 symlink 让 harness 直接读 checkout 中的 skill 文件——checkout 变动立刻被 harness 看见，不需要"安装"或"更新"命令。代价是 checkout 切到不兼容分支时所有 symlink 都受影响。

这条路径涉及**两层**：全局层（所有 session 共享）和项目层（单个项目的历史残留）。

### 第一步：刷新全局 symlink 层

```bash
bash <checkout>/scripts/link-skills.sh
```

`<checkout>` 是仓库 clone 的绝对路径，如 `~/code/skills`。

脚本遍历 checkout 中除 `deprecated/` 外的所有 bucket，在 `~/.claude/skills` 和 `~/.agents/skills` 下为每个 skill 建 symlink。

**它做什么：**

1. **新增**：新 skill → 新 symlink。
2. **覆盖**：已存在但指向旧位置的 symlink → 替换。
3. **不删旧**：改名或删除的 skill 的旧 symlink 会残留——脚本只管建和换，不管删。

**何时运行：** 每次 `git pull`、`git merge upstream/main` 或切换分支后。

### 第二步：清理改名或删除 skill 的残留

`link-skills.sh` 留下的旧 symlink 需要手动处理。比如 `writing-great-skills` 改名为 `writing-for-agents` 后，全局层会同时存在两个 symlink。

```bash
# 列出当前全局层所有 skill
ls ~/.claude/skills | sort
ls ~/.agents/skills | sort

# 删掉不再属于仓库的旧名称
rm -rf ~/.claude/skills/<old-name>
rm -rf ~/.agents/skills/<old-name>
```

### 第三步：处理旧项目的残留副本（如果需要）

如果早期把 skill 直接复制到了某些项目的 `.claude/skills` 目录，这些副本不会随全局层自动更新。对于想切换为依赖全局层的旧项目，运行仓库自带的迁移脚本：

**这条脚本路径只适用于单一 checkout + 全局 symlink 的旧模式。** 对同时支持 Codex 和 Claude Code、或已经有 `.agents/skills`、`.codex/skills`、嵌套 `skills-lock.json` 的项目，先按[修复手册](./repair-codex-and-claude-code-skills.md)人工确认唯一所有者；不要把 `--apply` 当成通用修复。

```bash
bash <checkout>/_faq_on_digest/06_how-to-update-global-and-project-skills/migrate-project-skills.sh --dry-run
```

逐行确认输出无误后：

```bash
bash <checkout>/_faq_on_digest/06_how-to-update-global-and-project-skills/migrate-project-skills.sh --apply
```

**运行前条件：**

1. `~/.agents/skills/ask-matt` 能解析回仓库 checkout，且全局层已刷新。
2. 仓库不是 shallow clone（需要完整 Git 历史来识别旧名称）。
3. 当前工作目录是**单个**要迁移的项目根目录。
4. 项目若有与当前或历史 skill 同名的**自定义目录**，先改名或移走。

**脚本做什么：**

- 为每个当前非 deprecated skill 建 symlink 指向 `~/.agents/skills/<name>`。
- 删除匹配 Git 历史中已改名或删除的旧名称的条目。
- 跳过已经是 symlink 的整个目录。
- **不触碰**不属于当前或历史 skill 名称集合的其他条目——你的项目自定义 skill 不会被误删。

**风险：** `--apply` 对命名匹配的目录执行替换或删除，**不创建备份**。dry run 不是形式步骤——它用来发现同名自定义 skill。对项目希望长期自行定制的 skill，不要迁移——继续作为项目文件维护。

脚本语法可独立检查：

```bash
bash -n <checkout>/_faq_on_digest/06_how-to-update-global-and-project-skills/migrate-project-skills.sh
```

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
| `claude plugins install mattpocock-skills` | 方式一 |
| `/plugin install mattpocock-skills` | 方式一 |
| `npx skills@latest add mattpocock/skills` | 方式二 |
| `bash scripts/link-skills.sh` 或手动建了 symlink | 方式三 |
| 不记得了——但 `~/.claude/skills/ask-matt` 是个 symlink | 方式三 |
| 不记得了——但 `/plugin list` 能看到 mattpocock-skills | 方式一 |

还是不确定？看 [04：正确安装方式](../04_the-correct-way-to-install/answer.md)，它会帮先选分发方式。
