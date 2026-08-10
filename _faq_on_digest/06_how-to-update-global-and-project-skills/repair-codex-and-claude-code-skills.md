# 通用手工清理 Codex / Claude Code 的重复与旧 skill

> [FAQ 首页](../README.md) · [06 的直接回答](./answer.md) · [本次实际项目的安装器与运行时调查](./skills-installation-research.md)

这份手册采用一个明确策略：**共享 skill 只依赖全局安装；任何项目目录和任意深度子目录都不保存 copy，只在确有必要时保存指向全局 canonical source 的 symlink。**

它是手工修复手册，不是迁移脚本。它适用于任意目录树：根目录、任意深度的子目录、monorepo package、嵌套 checkout、worktree、容器挂载或定制启动器注入的 root 都按同一规则处理。范围只有 Codex 和 Claude Code。

代码块里的 `<workspace>`、`<scope>`、`<name>`、`<backup>` 等尖括号内容都是待人工替换的占位符，不能原样执行。

不要把任意名为 `skills/` 的业务目录、应用 public skill、测试 fixture 或文档中的 `SKILL.md` 当成 Codex / Claude Code skill root。只有 `.agents/skills/`、`.claude/skills/`、`.codex/skills/`，或定制启动器明确配置的目录，才在本手册范围内。

## 要达到的状态

对同一个 skill 名称，所有实际 session 最终只读到同一个 physical `SKILL.md`。这个文件由全局安装拥有；本地没有第二份 copy。

~~~text
global canonical source
  ~/.agents/skills/<name>  ─┐
  ~/.claude/skills/<name>  ─┴─> same physical <name>/SKILL.md

optional local entries, only when a normal launcher needs them
  <scope>/.agents/skills/<name> ─┐
  <scope>/.claude/skills/<name> ─┼─> same physical <name>/SKILL.md
  <scope>/.codex/skills/<name>  ─┘
~~~

本地 entry 可以不存在。标准 Codex 已能使用 `~/.agents/skills/`、标准 Claude Code 已能使用 `~/.claude/skills/` 时，最干净的本地状态就是没有对应目录。只有定制启动器或项目约定必须要求本地入口时，才建立 symlink。

目录名相同、内容相同都不够。只要全局和本地各自存了一份 `<name>/SKILL.md`，它们就是两个不同 physical copy。不同目录的 symlink 若最终解析到同一文件，则是安全的。

`ask-matt` 不应作为模型自动发现的验收信号：它被设计为人显式调用的 router。去重后，Codex 用平时对应 `$ask-matt` 的显式调用方式，Claude Code 用平时对应 `/ask-matt` 的方式；不要为了修重复而删掉 invocation policy。

## `skills@1.5.22` 在这里的边界

本机核实的 `skills@1.5.22` 能在标准项目布局中安装 copy，并选择 Symlink 模式让 `.claude/skills/` 指向项目 `.agents/skills/`。它不能管理全局与任意深度子目录之间的所有权：

| 项目 | 它能做什么 | 为什么这里不拿它修复 |
| --- | --- | --- |
| `npx skills add ... --agent codex --agent claude-code` | 建立一份**项目拥有**的 canonical copy | 本策略禁止项目重新安装 copy |
| `skills-lock.json` | 记录安装来源、相对 skill path 与 hash | lock 不是运行时发现清单，且会诱导未来重新安装本地 copy |
| `npx skills experimental_install` | 从当前目录的 lock 恢复 universal `.agents/skills/` | 会重新产生项目 copy，不会去重或处理子目录 |
| `npx skills update` | 更新安装器已知的项目来源 | 不会让项目 entry 自动转成全局 symlink |

因此，所有将使用全局 skill 的 scope 中都不要运行 `npx skills add`、`npx skills update` 或 `npx skills experimental_install`。本目录刻意没有自动迁移脚本；必须先建立 scope map，再逐项备份、清理和链接。

## 0. 建立完整 scope map

先确定要修复的工作区 `<workspace>`。不要假设它只有一个项目或一层目录。

下面命令只读地列出候选位置，不是自动修复，也不是验收：

~~~bash
cd <workspace>
find . \
  \( -type d \( -name .git -o -name node_modules -o -name .venv \) \) -prune -o \
  \( -type d \( -path '*/.agents/skills' -o -path '*/.codex/skills' -o -path '*/.claude/skills' \) -o -type f -name skills-lock.json \) -print
~~~

把输出归属的每个目录记进一张 scope map。对于每个 scope，记录：

1. 团队是否会从这里启动 Codex / Claude Code，或在 session 中进入这里工作。
2. `.agents/skills/`、`.codex/skills/`、`.claude/skills/` 中每个同名 `<name>` 是 directory、symlink、断链还是不存在。
3. 是否有 `skills-lock.json`；若有，运行 `git rev-parse --show-toplevel` 并和父目录比较。nested lock 本身不是独立项目的证据。
4. 每个 symlink 的最终 target。只有同一个 physical `SKILL.md` 才能并存。

目录树可以任意深。一个子目录只要是可能的启动目录、独立 Git 项目，或会在正常工作流中被客户端发现，就必须在 map 里单独出现；不能只修最外层。

再把工作区外的 root 写进同一张 map：

- `~/.agents/skills/`
- `~/.claude/skills/`
- `$CODEX_HOME/skills`，若实际启动器仍使用它
- plugin、IDE wrapper、容器挂载、启动参数或环境变量注入的任何 skill root

对 map 中每个启动目录，还要沿父目录向上检查到其 Git / 项目边界之外实际会读取的位置。递归扫描只能发现 `<workspace>` **下面**的候选目录；它看不到工作区外的祖先 `.agents`、`.codex`、`.claude` root。上面的扫描也不会跟随工作区之外的 symlink 或容器挂载；它们都要手工加入。只排除确定是依赖或 Git 元数据的目录，不要为了加快扫描而跳过真实子项目。

建议按“启动目录 + skill 名称”维护这个表：

| 启动目录 | session 可能看到的 root | `<name>` 的所有入口与 realpath | 要做什么 |
| --- | --- | --- | --- |
| `<workspace>` | 全局、根 `.agents`、根 `.codex`、根 `.claude` | 逐项填写 | 移走 copy、保留空缺或建 link |
| `<workspace>/<child-a>` | 上一行加子目录 root | 逐项填写 | 同上 |
| `<workspace>/<child-b>/...` | 按实际启动器填写 | 逐项填写 | 同上 |

用 `ask-matt` 找物理入口即可；另选一个普通 skill，例如 `code-review`，避免把“不会自动调用 `ask-matt`”误判为安装失败。

## 1. 确认全局 canonical source

在移动任何本地项之前，人工确认全局层已经是唯一来源：

1. `~/.agents/skills/<name>` 和 `~/.claude/skills/<name>` 应解析到同一份当前 skill 内容，或至少二者最终都解析到同一 physical `SKILL.md`。
2. 全局 source 必须是团队愿意长期维护的位置，例如共享 checkout；不要让本地项目的旧 copy 反向成为“全局” target。
3. 若两份全局 entry 本身是不同 copy，先修全局层。未收敛的全局层不能作为本地 symlink 的 target。
4. 若 Claude Code plugin、IDE wrapper 或其他 distribution 也提供同名 skill，它是另一份 source。除非能证明它解析到同一 physical file，否则在该 launcher 中禁用或移除它；不要试图用本地文件 symlink 覆盖 plugin 内容。

如果某个 skill 是真正的项目自定义 skill，不属于这套全局集，不要强行链接它。它可以由项目拥有，但不能与全局同名 skill 同时对同一个 session 可见。

## 2. 先清理改名、删除和 deprecated skill

这一步和“处理重复”同等重要。全局链接脚本通常只会创建或刷新当前 skill 的 entry，不会主动删除已经改名、移除或移入 `deprecated/` 的旧名字；旧 symlink、断链和旧 directory 会继续被 Codex / Claude Code 看到。

先以当前全局 source 为准，为 map 里每个名字建立一张 legacy ledger：

| 找到的名字 | 分类 | 动作 |
| --- | --- | --- |
| 当前 source 中存在，且 global entry 健康 | 当前 skill | 保留 global canonical，清理本地 copy |
| 已改名，能明确找到 successor | 旧名 | 移走旧名；只按新名建立 global/local entry |
| 当前 source 中不存在、已 deprecated 或 global entry 断链 | 已移除 skill | 移走；不要重新建立 |
| 项目自定义且不与全局同名 | 自定义 skill | 不属于本手册的全局迁移，保留其项目 owner |
| plugin / wrapper 提供同名但不同 physical copy | 第二个 distribution | 在该 launcher 中禁用或移除它 |

**不要把旧名字 symlink 到 successor。** 例如本次调查中的 `writing-great-skills` 已由 `writing-for-agents` 取代。旧名应从全局和所有 local scope 中消失，而不是保留一个兼容 alias；否则人和 agent 仍可能调用过时的 skill identity。

先清理全局的旧名，再清理每个本地 scope 的同名 entry。用明确路径移动到全局备份区，不用 `rm -rf`：

~~~bash
mkdir -p <global-backup>/agents <global-backup>/claude
mv ~/.agents/skills/<old-name> <global-backup>/agents/<old-name>
mv ~/.claude/skills/<old-name> <global-backup>/claude/<old-name>
~~~

若旧 entry 只存在于一个 client root，只移动那一个。若它是断链 symlink，也照样移动 link 本身。随后从所有 project / nested `skills-lock.json` 移除旧名，或在本策略下移除整份 project lock；不能让将来的恢复命令把旧名装回来。

## 3. 逐项备份并移走本地 copy

先在工作区外建立带日期的备份目录，并记录 Git 状态：

~~~bash
cd <workspace>
git status --short
mkdir -p <workspace-parent>/<workspace-name>.skill-backup-YYYYMMDD
~~~

若 status 已包含 skill root 或 lock 的改动，先确认它们的来源。无关业务改动可以保留，但这次修复不要顺手 stage、覆盖或还原它们。

每次只处理一个明确的 `<scope>/<name>`。先比较全局 canonical 与本地项，再移动本地 copy：

~~~bash
diff -qr <global-canonical-skill-directory> <local-skill-directory>
mkdir -p <backup>/<scope-label>
mv <local-skill-directory> <backup>/<scope-label>/<name>
~~~

`diff` 有输出表示版本不同，不是可以直接覆盖的许可。备份后仍按全局 owner 的决定移走 local copy；不要根据时间戳或目录名反过来替换全局 source。

在每个嵌套 scope 中，分别处理 `.agents`、`.claude`、`.codex` entry。若 entry 是 symlink，`mv` 移动的是 link 本身，不会移动 target。不要用通配符、循环、`rm -rf`，或一次移动整个 `.agents`、`.claude`、`.codex` 目录，因为其中可能有项目自定义 skill。

只在 scope 中所有共享 skill 的 physical copy 都已移走后，才处理 `skills-lock.json`。仅删除 lock 不会阻止旧文件被加载；反过来，保留 lock 会让未来有人把 copy 装回来。

~~~bash
mkdir -p <backup>/<scope-label>/lock
cp <scope>/skills-lock.json <backup>/<scope-label>/lock/skills-lock.json
git rm <scope>/skills-lock.json
~~~

若 lock 未受 Git 跟踪，就把它移动到备份区，不要假装 `git rm` 会管理它。若 lock 还描述不属于全局集的项目资产，先把它拆分或确认所有权：移除所有属于全局集的 entry，只保留真正由项目拥有的内容；不能为了这套 skill 直接删除整份文件。

单项回退也保持手工、可见：移走刚建立的 local symlink，再把备份中的那一个 entry 移回原路径。不要为了回退而重跑安装器或恢复整棵目录。

## 4. 只在需要时建立本地 symlink

对 map 中每个实际需要本地路径的 launcher，创建指向全局 canonical directory 的 link；不需要本地路径的 scope 保持为空。

先确保旧 entry 已移走，再单独创建 parent 和 link：

~~~bash
mkdir -p <scope>/.agents/skills
ln -s <global-canonical-skill-directory> <scope>/.agents/skills/<name>
~~~

对 Claude Code 或定制 Codex launcher 需要的其他 root，重复相同原则：

~~~bash
mkdir -p <scope>/.claude/skills
ln -s <global-canonical-skill-directory> <scope>/.claude/skills/<name>
~~~

只有 map 显示实际启动器读取 `<scope>/.codex/skills/` 时，才为它建立同样的 symlink。三个本地 entry 可以都不存在，也可以都存在；关键是它们最终解析到同一个 global canonical directory，绝不能各自重新安装 copy。

不要在任何本地或嵌套 scope 运行 `npx skills add` 来创建这些链接。安装器的 Symlink 模式以**项目** `.agents/skills/` 为 canonical，和这里的全局 owner 策略不是同一件事。

## 5. 让 Git 不再恢复旧 copy

全局 symlink 通常含有机器特定的绝对路径，不应直接提交到项目仓库。若本地 entry 原来受 Git 跟踪，先在仓库本地的 `.git/info/exclude` 中手工加入该**具体 entry path**，再从索引中移除旧 copy；这会保留 working tree 文件，随后可安全移动它并建立一个被本地忽略的 symlink：

~~~bash
git rm -r --cached -- <local-entry>
git diff --cached -- <local-entry>
~~~

不要在仓库根执行广泛的 `git add -A`，也不要 stage 新的机器特定 symlink。审阅后提交的是旧 tracked copy 和 project lock 的删除；本地 symlink 由每台机器的全局 skill setup 提供。

只有在 symlink target 是仓库内稳定的相对路径、且团队明确要把它作为可移植项目配置时，才可以提交 symlink。那不是本手册的默认策略。

## 6. 人工验收

这里不设自动化验收命令。定制过的 Codex / Claude Code 启动方式才是事实来源。

1. 结束已有 session。按团队日常方式，从 map 中每一个实际使用的启动目录启动新的 Codex 和 Claude Code session。
2. 在文件浏览器或编辑器中打开 global canonical `<name>/SKILL.md`，再打开每个保留的 local entry。所有 entry 都应进入同一份内容；没有必要存在的本地 entry 应不存在。
3. 在 Codex 中用平时的显式调用方式调用 `$ask-matt` 和一个普通 skill，例如 `$code-review`。在 Claude Code 中做等价的 `/ask-matt` 与 `/code-review` 调用。若 wrapper 改写了 `$` 或 `/` 语法，使用它平时对应的方式。
4. 每个调用都应命中当前全局内容，不应出现找不到、歧义、旧版本或来自错误 scope 的结果。
5. 对每个实际会使用的嵌套启动目录重复第 3 和第 4 步。通过根目录不代表任意子目录已经安全。

任意一步失败时，记录实际启动命令、工作目录、看到的内容和报错，把漏掉的 root 或子目录补回 scope map。不要用一次 `npx skills list`、`codex debug` 或脚本输出覆盖这个现场信号。

备份保留到至少一次正常的 Codex 与 Claude Code 工作流都通过之后。

## 不要误修 `ask-matt`

| 现象 | 原因 | 正确处理 |
| --- | --- | --- |
| Codex 自动可用 skill 列表没有 `ask-matt` | 该 skill 明确禁止隐式调用 | 正常；由人显式调用 |
| 显式调用 `ask-matt` 选不中 | 有不同 physical copy，或没有正确的全局/local entry | 回到 scope map，收敛为一个 global file |
| Claude Code 的 `ask-matt` 不存在 | global entry 缺失、local link 断裂，或启动器仍暴露旧 copy | 修复 link，并按日常启动方式人工确认实际来源 |
| 两个客户端显示的 router 内容不同 | 两边没有解析到同一个 global source | 修复 global entry 或本地 symlink target |

若产品想让模型自动选择 router，那是 skill 的产品行为变更，不是安装修复：必须同时修改 Claude frontmatter 和 Codex 的 `agents/openai.yaml` policy，并同步发布入口。

## 本次项目的例子

`/Users/bowhead/ai_deerflow_deep_research_v2` 是这类问题的一张**初始** scope map：调查开始时，根目录、`deep_research_harness/`、全局 root 都有同名 skill，且根目录还有 `.codex/skills/`。它还保留了旧名 `writing-great-skills`，而当前 source 使用 `writing-for-agents`。按本手册，它们都应移走 local copy 和旧名；仅在启动器确实需要时，改为链接到全局 canonical source。具体证据、版本和 lock 差异在[安装器与运行时调查](./skills-installation-research.md)。

这个例子里的 `deep_research_harness/` 没有特殊地位。其他项目中出现的任意子目录，都按 scope map 中的独立 scope 处理。
