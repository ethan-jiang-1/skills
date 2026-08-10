# Codex / Claude Code skill 安装与重复项调查

> 这是[通用手工清理 Codex / Claude Code 的重复与旧 skill](./repair-codex-and-claude-code-skills.md)的证据记录，不是可直接执行的迁移脚本。结论按 `skills@1.5.22`、`codex-cli 0.147.0` 和本机 Claude Code `2.1.220` 核实；升级版本后应重新验证。目标项目通过定制启动方式使用这两个客户端，因此这些结论是盘点依据，不替代用实际启动方式进行的人工验收；启动器额外注入的 root 必须另行纳入盘点。

## 结论

- `skills-lock.json` **不是** Codex 或 Claude Code 的运行时发现清单。它本身不会让一个 skill 被加载两次；实际的多个物理目录或不同 realpath 才会。
- `skills@1.5.22 experimental_install` 只是从**当前工作目录**的 lock 恢复 universal skill 到 `.agents/skills/`。它不扫描父/子项目、不比较两个 lock、不删除旧副本，也不重建 `.claude/skills/` 或处理 `.codex/skills/`。
- 同名但不同物理文件对 Codex 是“裸名称不能选中”的直接原因；对 Claude Code，较早加载的全局项会遮蔽项目项。只有多个入口最终解析到**同一个** `SKILL.md` 文件，才可安全共存。

因此，修复的对象不是 lock 文件的文本差异，而是每个运行时实际可见的 skill 根目录。先盘点、备份和确定唯一所有者；本 FAQ 选择全局 owner，所以 local scope 只建立指向全局 source 的 symlink，不使用安装器。只有另行决定项目 owner 时，才在清理完成后考虑安装器；不要把 `experimental_install` 当作去重器。本目录不提供自动迁移脚本。

## 目标项目的初始调查快照

本次调查开始时，`/Users/bowhead/ai_deerflow_deep_research_v2` 与其子目录 `deep_research_harness/` 各有一份 `skills-lock.json`。两份 lock 各记录 22 个同名 skill，来源和路径相同，只有 `to-tickets.computedHash` 不同。同时磁盘上存在根目录 `.agents/skills/`、`.claude/skills/`、`.codex/skills/`，以及嵌套目录自己的 `.agents/skills/` 和 `.claude/skills/`。以 `ask-matt` 为例，当时至少有根 `.agents`、根 `.codex`、嵌套 `.agents` 与全局 `~/.agents` 四个不同的 canonical 文件位置。

这是一份初始证据快照，不是该工作区的永久状态。修复期间文件可能已被人移动或删除；再次操作任何项目时，都必须按[通用手工清理手册](./repair-codex-and-claude-code-skills.md)重新建立 scope map，不能直接照抄这里的目录清单。

旧名也在运行时范围内：全局 `~/.agents/skills/writing-great-skills` 与 `~/.claude/skills/writing-great-skills` 仍是 symlink，但它们的 target 已不存在；当前有效 source 是 `writing-for-agents`。根和嵌套的 lock 仍记录 `writing-great-skills`。这证明只刷新当前 symlink 不能完成清理：改名、删除、deprecated 与断链 entry 也必须从全局、项目和 nested scope 逐项移走，且不能把旧名 alias 到 successor。

两个 lock 是两个独立的“安装/更新所有权”状态：在各自目录运行恢复或更新会各自写出一套 `.agents/skills/`。这会**间接**制造重复项，但 lock 没有 agent 目标目录、symlink 拓扑或“哪个 lock 是唯一所有者”的字段，不能据此完成去重。

来源：[`local-lock.ts`](https://github.com/vercel-labs/skills/blob/v1.5.22/src/local-lock.ts)。

## `skills@1.5.22` 实际能安装什么

安装器将 Claude Code 项目目标映射为 `.claude/skills/`，并把使用 `.agents/skills/` 的 agent 归为 universal；Codex 的项目安装因此以 `.agents/skills/` 为 canonical 位置。选择 **Symlink** 时，内容放在 canonical `.agents/skills/<name>`，其他入口应指向这一份内容；选择 Copy 会留下独立副本。

`experimental_install` 读取的只是 `join(cwd, "skills-lock.json")`，按来源分组后以 `yes: true` 调用普通安装流程，并只恢复 universal `.agents/skills/`。它没有祖先目录遍历、删除逻辑或跨 lock 协调。因此它只能在清理完成、并且已经选定唯一项目所有者后，在该所有者的目录中用于恢复声明的内容。

安装器 README 对 Codex 全局路径的表述与实现中的 universal canonical 路径并不完全一致；并且列出/覆盖检查与运行时加载的根目录并非同一套逻辑。`npx skills list` 适合检查安装器状态，**不能**作为 Codex 运行时重复项的唯一证据。

来源：[`agents.ts`](https://github.com/vercel-labs/skills/blob/v1.5.22/src/agents.ts)、[`installer.ts`](https://github.com/vercel-labs/skills/blob/v1.5.22/src/installer.ts)、[`install.ts`](https://github.com/vercel-labs/skills/blob/v1.5.22/src/install.ts)、[README](https://github.com/vercel-labs/skills/blob/v1.5.22/README.md)。

## Codex 的真实发现与重名规则

Codex `0.147.0` 会从项目配置层的 `<project>/.codex/skills` 加载 skill，也会加载当前项目根到启动工作目录之间每一级 `.agents/skills/`；用户 `$CODEX_HOME/skills` 虽被标为 deprecated，当前仍会加载，用户 `~/.agents/skills` 也会加载。plugin 和额外 roots 还可能增加来源。也就是说，从仓库根启动与从 `deep_research_harness/` 启动并不等价，后者会多看到嵌套 `.agents/skills/`。

Codex 会跟随目录 symlink 并 canonicalize `SKILL.md`，以 canonical 路径去重，**不会按 skill 名称去重**。因此两个 symlink 都解析到同一文件可以折叠；内容完全相同、但位于不同目录的两个 copy 仍是两个已加载 skill。裸 `$ask-matt` 只有在已启用的同名 skill 恰好为一个时才会被选择；有两个或更多时，Codex 有意跳过这个裸名称。这正是“明明有文件却有时找不到”的原因。

来源：[`host_roots.rs`](https://github.com/openai/codex/blob/rust-v0.147.0/codex-rs/ext/skills/src/host_roots.rs)、[`config_layer_source.rs`](https://github.com/openai/codex/blob/rust-v0.147.0/codex-rs/config/src/config_layer_source.rs)、[`loader.rs`](https://github.com/openai/codex/blob/rust-v0.147.0/codex-rs/core-skills/src/loader.rs)、[`root_loader.rs`](https://github.com/openai/codex/blob/rust-v0.147.0/codex-rs/core-skills/src/root_loader.rs)、[`selection.rs`](https://github.com/openai/codex/blob/rust-v0.147.0/codex-rs/skills/src/selection.rs)。

## Claude Code 的真实发现与重名规则

Claude Code 的用户级目录默认是 `${CLAUDE_CONFIG_DIR:-~/.claude}/skills`。项目 skill 从启动目录向 Git/project 边界向上查找 `.claude/skills/`，启动时不会递归扫描子目录；但在处理子树内文件后，嵌套 `.claude/skills/` 可以被动态发现。因此从不同目录启动、或后来操作 `deep_research_harness/` 下的文件，都可能改变可见 skill。

该版本会跟随 symlink，并按 `SKILL.md` 的 realpath 跳过同一个文件的第二个入口；不同 physical copy 同名不会以名称去重。静态 skill 的加载顺序是 policy、用户全局、项目目录等，命令解析取第一个精确名称，所以单独存在的全局 `~/.claude/skills/ask-matt` 会遮蔽项目 `.claude/skills/ask-matt`。另一个容易误修的点是：普通 skill 的调用名来自目录名；只改 frontmatter 的 `name:` 不会解决 `/ask-matt` 名称冲突。

官方文档的目录约定见 [Claude Code skills 文档](https://code.claude.com/docs/en/skills)。上述发现顺序、realpath 去重和解析顺序来自本机已验证为 `2.1.220` 的官方发行二进制；该版本可由 [官方 changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md#21220) 确认。

## 修复不变量

对每一个会被同一 session 看见的同名 skill，保留一个 physical `SKILL.md`。若 Codex 和 Claude Code 都需要它，推荐让项目 `.agents/skills/<name>` 成为 canonical copy，`.claude/skills/<name>` 指向它；`.codex/skills/` 只能保留不与它同名的 Codex 专属 skill。嵌套 lock 只有在嵌套目录确实是独立项目、且需要独立版本时才应存在；否则应先迁移/备份其内容，再收敛为根 lock。

全局副本也属于该不变量：Codex 的 `~/.agents/skills` 与 `$CODEX_HOME/skills`、Claude Code 的 `~/.claude/skills` 都必须纳入盘点。不要只凭 `npx skills list` 判断成功。完整的逐项备份、移动、重建 symlink 与验收步骤见[修复手册](./repair-codex-and-claude-code-skills.md)。

## `ask-matt` 的独立限制

去重只恢复明确选择的可靠性，不会改变 router 的调用策略。此仓库的 [`ask-matt`](../../skills/engineering/ask-matt/SKILL.md) 设置了 `disable-model-invocation: true`，其 [`agents/openai.yaml`](../../skills/engineering/ask-matt/agents/openai.yaml) 也设置了 `policy.allow_implicit_invocation: false`。所以验收应是人显式输入 Codex 的 `$ask-matt` 或 Claude Code 的 `/ask-matt`，而不是期待模型自动调用它。
