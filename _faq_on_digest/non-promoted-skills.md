# Q: misc/、in-progress/、deprecated/ 里的 skill 能用吗？为什么 installer 不显示？

**能用。installer 不显示只是因为它们不在 `plugin.json` 的白名单里。**

## 为什么不进白名单

按 `CLAUDE.md` 的规则，只有 `engineering/` 和 `productivity/` 这两个 **promoted bucket** 里的 skill 才需要出现在 `plugin.json` 和 README 中。

其他 bucket 的角色：

| Bucket | 定位 | 例子 |
|---|---|---|
| `misc/` | 保留但不推广，偶尔用 | `git-guardrails-claude-code`、`setup-pre-commit` |
| `personal/` | 作者自己的设置，不适合通用 | `edit-article`、`obsidian-vault` |
| `in-progress/` | 草稿，还没准备好发布 | `wayfinder`、`wizard`、`claude-handoff` |
| `deprecated/` | 废弃不用了 | `qa`、`design-an-interface` |

## 怎么用它们

手动拷或 symlink：

```bash
# misc 里的 skill
cp -r skills/misc/git-guardrails-claude-code ~/.claude/skills/git-guardrails-claude-code

# in-progress 里的 skill（注意：可能不稳定）
cp -r skills/in-progress/wayfinder ~/.claude/skills/wayfinder
```

## 哪些值得看

- **`misc/git-guardrails-claude-code`** — 阻止危险的 git 操作（force push 等）
- **`misc/setup-pre-commit`** — 配置 pre-commit hook
- **`in-progress/wayfinder`** — issue 的依赖关系管理和导航（看起来快完成了，最近的 commit 都在改它）
- **`in-progress/wizard`** — 交互式向导模板

## 哪些该避开

- **`deprecated/` 里的一切** — 已被官方放弃。`qa` 用的是旧版的 `UBIQUITOUS_LANGUAGE.md` 而不是现在的 `CONTEXT.md`。
- **`personal/`** — 除非你恰好也用 Obsidian 并且有相同的设置，否则 `obsidian-vault` 对你没用。

## 为什么这样设计

这是开源的常见模式：维护者有很多自己用的工具（personal/）、实验中的想法（in-progress/）、偶尔有用的工具（misc/）——但只把"打磨过的、通用的、有文档的"promote 给最终用户。白名单不是"其他的是坏的"，而是"我们只担保这 20 个的质量和文档"。
