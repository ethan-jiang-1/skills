# A

**三种方式：Claude Code 插件（整包）、installer 勾选、手动拷目录。**

因为"安装"就是往正确位置放一个含 `SKILL.md` 的目录。Claude Code 不关心目录是 symlink、是拷的、还是插件装的。

- **Claude Code 插件（整包）**：`claude plugins install mattpocock-skills`——装全部 22 个 promoted skill，订阅式、自动更新。**不能只装部分**——它是整包。
- **installer 勾选**：`npx skills@latest add mattpocock/skills`，弹出选择器勾选你要的（Codex 和其他 agent 用这条；**Claude Code 用户想只装部分也可以用这条**）。
- **手动**：`cp -r skills/engineering/tdd ~/.claude/skills/tdd`，或者建 symlink。

**想只装部分** → 用 npx 勾选或手动拷（插件路径做不到部分安装）。大部分 skill 是独立的，拷走就能用。少数有依赖关系（详见 `dependencies.md`）。非 promoted bucket 里的 skill 也能用，手动拷过去就行（详见 `non-promoted.md`）。

**⚠️ 别插件和 npx 两条都装**——会得到每个 skill 两遍。二选一：要么订阅整包（插件），要么编辑式（npx/manual）。

建议按需安装：先装 `ask-matt`（路由表），再按你想走的流程逐步加。
