# 安装机制

## 一句话

安装原理极其简单：**symlink + 清单文件**。没有包管理器、没有编译、没有注册表。

## 两条安装路径

| 路径 | 受众 | 依据 | 链接范围 |
|---|---|---|---|
| `npx skills@latest add mattpocock/skills` | 最终用户 | `plugin.json`（仅 promoted skill） | 用户自选 |
| `scripts/link-skills.sh` | 维护者（dev-only） | 递归 `find` 所有 `SKILL.md` | 全部（含非 promoted） |

两条路径的最终产物一样：`~/.claude/skills/<skill-name>` → 指向 repo 中 skill 目录的 symlink。

## 关键文件

### `plugin.json`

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

这就是一个**白名单**。`skills.sh` 的 CLI 读这个文件来决定哪些 skill 可以展示给用户安装。`misc/`、`personal/`、`in-progress/`、`deprecated/` 里的 skill 不出现在这里。

### `link-skills.sh`

只有 57 行。核心逻辑：

```bash
# 找到所有 SKILL.md（排除 deprecated）
find "$REPO/skills" -name SKILL.md -not -path '*/deprecated/*'

# 对每个目标目录（~/.claude/skills, ~/.agents/skills）
# 创建 symlink
ln -sfn "$src" "$target"
```

脚本明确标注了 "dev-only"——它给维护者用，一次性链接所有 skill（包括非 promoted 的），方便开发调试。

## Claude Code 怎么发现 skill

Claude Code 启动时扫描 `~/.claude/skills/`，找到所有包含 `SKILL.md` 的子目录。仅此而已。它不读 `plugin.json`——那个文件是给 `skills.sh` CLI 用的。

## 更新机制

因为 symlink 指向 repo 内部，更新只需要 `git pull`。不需要重装。不需要重新运行安装器。

## 关键洞察

1. **零依赖安装**：不需要 npm、不需要注册表、不需要后台服务。symlink 是操作系统原语。
2. **plugin.json 和 Claude Code 是解耦的**：plugin.json 服务于安装器（skills.sh CLI），Claude Code 服务于 symlink。两者各司其职，互不依赖。
3. **dev-only 脚本和生产安装器的分工很清楚**：维护者用 `link-skills.sh` 链接一切，用户用 `skills` CLI 按需选择。两个入口，同一结果。
