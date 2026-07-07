# A

**两种方式都行：用 installer 勾选，或者手动拷目录。结果一样。**

因为"安装"就是往 `~/.claude/skills/<name>/` 里放一个含 `SKILL.md` 的目录。Claude Code 不关心这个目录是 symlink 还是拷过来的。

- **用 installer**：`npx skills@latest add mattpocock/skills`，弹出选择器勾选你要的
- **手动**：`cp -r skills/engineering/tdd ~/.claude/skills/tdd`，或者建 symlink

大部分 skill 是独立的，拷走就能用。少数有依赖关系（详见 `dependencies.md`）。非 promoted bucket 里的 skill 也能用，手动拷过去就行（详见 `non-promoted.md`）。

建议按需安装：先装 `ask-matt`（路由表），再按你想走的流程逐步加。
