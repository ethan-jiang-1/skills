# Q: skill 这么多，我只想要其中几个，最好的方式是什么？

**两种方式都行，看你图方便还是图灵活。**

## 方式一：用 installer（方便）

```bash
npx skills@latest add mattpocock/skills
```

会弹出一个交互式选择器，列出 `plugin.json` 里的 20 个 skill，你勾选想要的就行。installer 帮你建 symlink。

**适合**：第一次装、不确定要哪些、不想手动操作。

## 方式二：手动拷（灵活）

```bash
cp -r skills/engineering/tdd ~/.claude/skills/tdd
```

或者建 symlink：

```bash
ln -s /path/to/skills/skills/engineering/tdd ~/.claude/skills/tdd
```

两种方式 Claude Code 都认——它只扫描 `~/.claude/skills/` 下有没有含 `SKILL.md` 的子目录，不管是怎么来的。

**适合**：很清楚自己要什么、想装非 promoted skill、或者不想依赖 installer CLI。

## 建议的安装顺序

不用一次装 20 个。按需加：

1. **先装 `ask-matt`** — 它是路由表。之后你不知道该用哪个 skill 时输入 `/ask-matt`，它告诉你。但它指的路需要对应的 skill 已安装。
2. **装你想走的主流程** — 比如 `grill-with-docs` + `to-prd` + `to-issues` + `implement` + `tdd` + `code-review` 是一条完整的 idea→ship 链路。
3. **其余按需加** — 碰到 bug 了装 `diagnosing-bugs`，想整理 issue 了装 `triage`。

## 为什么 installer 只显示 20 个

`plugin.json` 是白名单。`misc/`、`personal/`、`in-progress/`、`deprecated/` 里的 skill 不在白名单里——但你手动拷过去照样能用。
