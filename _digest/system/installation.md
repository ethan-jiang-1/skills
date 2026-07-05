# 安装机制

## 一句话

"安装"就是往 `~/.claude/skills/` 里放一个指向 skill 目录的 **symlink**。没了。

## 直接拷过去就行

对。你完全可以把一个 skill 目录直接拷到 `~/.claude/skills/<skill-name>/`，Claude Code 就能用了。因为 Claude Code 的发现机制极其朴素：

> 启动时扫描 `~/.claude/skills/`，找到所有包含 `SKILL.md` 的子目录。

它不在乎这个目录是怎么来的——symlink、手动复制、`git clone` 丢进去、都行。只要目录里有一个合法的 `SKILL.md`，就是一个有效的 skill。

## 那 `npx skills@latest add` 到底干了什么

你说的"装"指的是这个命令。它做的事情：

1. 从 GitHub 拉下 `mattpocock/skills` 这个 repo
2. 读 `plugin.json`，展示一个 skill 列表让你勾选
3. 对你勾选的每个 skill，在 `~/.claude/skills/<skill-name>` 建一个 symlink，指向 repo 里的 skill 目录

就这三步。没有编译、没有注册表、没有 npm install、没有后台服务。`skills.sh` 这个 CLI 本质上是一个**交互式 symlink 创建器**。

## 两条路径，同一结果

| 怎么做的 | 给谁用 | 产物 |
|---|---|---|
| `npx skills@latest add mattpocock/skills` | 最终用户 | `~/.claude/skills/<name>` → repo 目录（symlink） |
| `scripts/link-skills.sh` | 维护者 | 同上，但一次性链接所有 skill（含非 promoted） |
| 手动 `cp -r` | 随便谁 | `~/.claude/skills/<name>/SKILL.md`（真实文件） |

三条路径的结果对 Claude Code 来说**完全等价**。它不区分 symlink 和真实目录。

## plugin.json 的角色

```json
{
  "name": "mattpocock-skills",
  "skills": [
    "./skills/engineering/ask-matt",
    "./skills/productivity/grill-me",
    ...
  ]
}
```

这个文件**只被 `skills.sh` CLI 读**。Claude Code 不看它。它的唯一作用就是告诉 CLI："这个 repo 里哪些 skill 是可以展示给用户安装的"。

`misc/`、`personal/`、`in-progress/`、`deprecated/` 里的 skill 不出现在 `plugin.json` 里——不是它们不能工作，只是它们不被 promoted。你手动拷过去照样能用。

## 更新也不需要"重装"

因为 symlink 指向 repo 内部，`git pull` 之后 skill 自动就是最新的。手动复制的目录需要手动重新复制——这是 symlink 相比 `cp` 的唯一优势。

## 关键洞察

1. **"安装"这个词太重了**。这里没有依赖解析、没有版本锁定、没有编译构建。就是在正确的位置放一个正确的文件。你直接 `cp -r skills/engineering/tdd ~/.claude/skills/tdd` 就能用。
2. **skill 的"可移植性"来自它的自包含设计**。每个 skill 目录是一个独立单元——一个 `SKILL.md` 加上可选的 disclosed reference 文件。只要目录完整，拷到哪都能跑。
3. **`skills.sh` CLI 的价值不在技术上，在发现上**——它让你不需要手动去 GitHub 找 repo、不需要知道 skill 目录结构、不需要手动建 symlink。但这一切你手动做也完全没问题。
