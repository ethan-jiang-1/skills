# 手工修复 Codex / Claude Code 的重复 skill

> [FAQ 首页](../README.md) · [06 的直接回答](./answer.md) · [安装器与运行时调查](./skills-installation-research.md)

这不是一个可直接运行的迁移脚本。它让人逐项核对、逐项移动、每一步都能回退。范围只有 Codex 和 Claude Code；不要使用 `--all`，也不要顺手重装其他 agent。

这两个客户端在这个项目里有自己的启动方式，不把上游原生 CLI 的目录规则当成绝对真相。请始终通过日常使用的启动命令进行最后验证；若启动器额外注入了 skill 根目录，也把它纳入本手册的盘点。唯一不变的规则是：**同一实际 session 可见的同名 skill，必须只解析到一个物理 `SKILL.md`。**

`deep_research_harness/config/public-skill/`、DeerFlow 的运行时 `skills/` 目录，以及项目的业务配置不是 Codex / Claude Code 的安装目录。本手册不移动它们。

## 结论

这个项目目前同时保留了根目录 `.agents/skills/`、根目录 `.codex/skills/`、根目录 `.claude/skills/`、嵌套 `deep_research_harness/.agents/skills/`、嵌套 `.claude/skills/`，以及全局 `~/.agents/skills/` / `~/.claude/skills/` 中的同名项。

在本机核实的 Codex 版本中，多个 skill 根目录会被合并，但不会按 skill 名称去重。对于显式 `$name` 选择，只要同名项多于一个，裸名称就不会选择其中任何一个。这是“有时找不到 skill”的直接原因。定制启动器可能增加根目录，因此要以实际 session 的人工验证为准。完整证据和源码链接见[调查记录](./skills-installation-research.md)。

`ask-matt` 还有一个独立事实：它本来就是**人显式调用**的 router。它的 `SKILL.md` 使用 `disable-model-invocation: true`，`agents/openai.yaml` 使用 `policy.allow_implicit_invocation: false`。清除重复后，Codex 模型仍不会自动挑选它；人应显式输入 `$ask-matt`，Claude Code 人应显式输入 `/ask-matt`。不要为了修重复而删掉这两个策略。

## 目标状态

选择“项目拥有”（本项目推荐，因为它已经提交了 `skills-lock.json`）时，目标是：

~~~text
<repository root>/
  skills-lock.json                         # 唯一的项目 lock
  .agents/skills/<name>/                   # canonical physical copy（本项目选择）
  .claude/skills/<name> -> ../../.agents/skills/<name>
                                              # Claude Code 的入口，不是第二份 copy
  .codex/skills/                           # 可留 Codex 专属 skill；不能有上面同名的 copy
  deep_research_harness/
    # 没有第二份 skills-lock.json 或旧 .agents/.claude 同名副本
~~~

这里选择 `.agents/skills/<name>` 作为 canonical physical copy，Claude Code 通过 `.claude/skills/<name>` 的 symlink 读取同一内容。symlink 是同一份内容的入口，不是第二个版本。若定制启动器还读取其他根目录，其中的同名入口也必须指向这个同一文件，或被移走。

若选择“全局拥有”，则反过来：项目入口可以不存在，或只能 symlink 到全局的同一物理文件；不要保留第二份 copy。它不适合需要可复现项目依赖的仓库，也不建议用于这个项目。

## skills 1.5.22 到底解决了什么

以下结论以本机观察到的 `skills@1.5.22` 为准。先确认版本；未来版本可能改变实现。

~~~bash
npx --yes skills@1.5.22 --version
~~~

| 功能 | 它解决什么 | 它不解决什么 |
| --- | --- | --- |
| `npx skills add ... --agent codex --agent claude-code`，选择 Symlink | 在 `.agents/skills/` 放 canonical copy，并给 Claude Code 建 `.claude/skills/` 链接 | 不会识别或清掉旧 `.codex/skills/`、父/子项目和全局副本 |
| `skills-lock.json` | 记录安装 skill 的来源、路径和 hash | 不记录 agent 目标目录、symlink 拓扑，或哪个 lock 是唯一所有者 |
| `npx skills experimental_install` | 从**当前目录**的 lock 恢复 universal skill 到 `.agents/skills/` | 不恢复 Claude Code 链接，不删除冲突来源，不比较父/子 lock |
| `npx skills update` | 更新安装器已知的来源 | 不会把重复名称收敛为一个所有者 |

因此 `experimental_install` 不是修复命令。当前根 lock 还保留了已改名的 `writing-great-skills`，而根 `.agents/skills/` 已使用 `writing-for-agents`；直接 restore 会把旧状态重新装回去。

也不要对这个项目运行本目录的 `migrate-project-skills.sh --apply`。它会替换命名命中的目录，却不知道 Codex 最终加载哪些 ancestor/global roots，也不会把锁文件收敛为一个所有者。

## 0. 只读盘点

从**仓库根目录**开始，而不是从 `deep_research_harness/` 开始：

~~~bash
cd /Users/bowhead/ai_deerflow_deep_research_v2
git rev-parse --show-toplevel
git -C deep_research_harness rev-parse --show-toplevel
~~~

两条命令必须打印同一个根目录。它们相同才说明嵌套目录不是独立 Git 项目，不应维护第二份 project skill lock。

查看 lock：

~~~bash
jq -r '.skills | keys[]' skills-lock.json | sort
jq -r '.skills | keys[]' deep_research_harness/skills-lock.json | sort
diff -u skills-lock.json deep_research_harness/skills-lock.json
~~~

两个 lock 的 `computedHash` 不同只说明内容版本不同，不能单独证明 nested lock 应保留。这里要比较的是名称、来源和所有者，而不是期待整个 JSON 完全相同。

人工记录 `ask-matt` 的每个已知磁盘入口。下面只是盘点命令，不是验收，也不代表定制启动器只会读取这些目录：

~~~bash
ls -ld \
  .agents/skills/ask-matt \
  .codex/skills/ask-matt \
  .claude/skills/ask-matt \
  deep_research_harness/.agents/skills/ask-matt \
  deep_research_harness/.claude/skills/ask-matt \
  ~/.agents/skills/ask-matt \
  ~/.claude/skills/ask-matt
~~~

用同样的方式记录 `code-review` 等普通 skill。要特别标出是目录还是 symlink，以及每个 symlink 实际解析到哪里。两个入口解析到同一个 `SKILL.md` 可以共存；两个内容相同但位于不同目录的 copy 不可以。

不要把 `npx skills list`、`codex debug` 或其他工具输出当作唯一事实：它们可能看不到定制启动器加上的根目录。它们可用于排查，但本手册的最终验收在第 3 节由人通过正常工作流完成。

## 1. 选择所有者并备份

本项目应选择**项目拥有**。先记录工作区状态，并在项目外建一个备份目录；日期使用当天实际日期。

~~~bash
git status --short
mkdir -p ../ai_deerflow_deep_research_v2.skill-backup-YYYYMMDD
~~~

若状态里已有 skill 目录或两个 lock 的改动，先弄清它们属于谁；不要把它们混进本次修复。无关的业务改动可以保留，但不要在本次修复中顺手 stage 或覆盖。

不要执行 `rm -rf`，不要写循环，也不要一次移动整个 `.agents`、`.claude` 或 `.codex` 目录。先比较一个条目，再移动**一个明确命名的目录**：

~~~bash
diff -qr .agents/skills/ask-matt .codex/skills/ask-matt
mkdir -p ../ai_deerflow_deep_research_v2.skill-backup-YYYYMMDD/codex
mv .codex/skills/ask-matt \
  ../ai_deerflow_deep_research_v2.skill-backup-YYYYMMDD/codex/ask-matt
~~~

`diff` 有输出时不等于可以覆盖：它表示两个版本有差异，应先决定根 `.agents` 还是另一个 copy 才是要保留的内容。

对每个同时出现在根 `.agents/skills/` 和根 `.codex/skills/` 中、且确认来自同一套 `mattpocock/skills` 的名称，重复这项人工检查。不要移动只存在于 `.codex/skills/` 的 Codex 专属 skill。

对根 `.claude/skills/` 中同一来源的目录也这样处理；先移动旧 copy，稍后由安装器重建 symlink。不要碰 `polish-openspec-change` 或任何未确认属于 `mattpocock/skills` 的项目自定义 skill。

嵌套 `deep_research_harness/.agents/skills/` 是旧副本。**不能只删除 nested lock**：只要其中的 physical skill 还在，Codex 仍可能加载它。对每个确认无项目独有内容的名称，先移动嵌套 Claude 入口，再移动嵌套 `.agents` 的 physical copy：

~~~bash
mkdir -p ../ai_deerflow_deep_research_v2.skill-backup-YYYYMMDD/nested-claude
mkdir -p ../ai_deerflow_deep_research_v2.skill-backup-YYYYMMDD/nested-agents
mv deep_research_harness/.claude/skills/ask-matt \
  ../ai_deerflow_deep_research_v2.skill-backup-YYYYMMDD/nested-claude/ask-matt
mv deep_research_harness/.agents/skills/ask-matt \
  ../ai_deerflow_deep_research_v2.skill-backup-YYYYMMDD/nested-agents/ask-matt
~~~

重复到每个旧副本都已移走。随后先备份 nested lock；只有明确决定让根 lock 成为唯一项目所有者时，才把它作为受版本控制的删除：

~~~bash
mkdir -p ../ai_deerflow_deep_research_v2.skill-backup-YYYYMMDD/nested-lock
cp deep_research_harness/skills-lock.json \
  ../ai_deerflow_deep_research_v2.skill-backup-YYYYMMDD/nested-lock/skills-lock.json
git rm deep_research_harness/skills-lock.json
~~~

`git rm` 是一次明确的版本控制变更，不是临时文件操作；在继续前确认其 staged diff 只包含这份 nested lock。

全局层是机器级选择。不同 physical copy 的同名 `~/.agents/skills/<name>` 仍会被 Codex 加载，`~/.claude/skills/<name>` 仍会被 Claude Code 加载，因此不能与项目 copy 并存。若全局入口与项目入口都解析到**同一个** `SKILL.md`，技术上可以共存，但那是“全局拥有”，不是可复现的项目拥有。只有确认其他项目不依赖全局 copy 后，才按同样的逐条 `mv` 方式备份它们；否则停在这里，先决定改成全局拥有。

## 2. 重新建立同一份内容

确认旧 copy 已备份、全局冲突已处理后，若日常启动器使用标准 `.agents` / `.claude` 约定，可在仓库根运行**交互式**安装。它是重建入口的工具，不是去重器：

~~~bash
npx skills@1.5.22 add mattpocock/skills --agent codex --agent claude-code
~~~

操作规则：

1. 只选择本项目决定保留的 skill；不要选择所有 agent。
2. 安装器询问安装方式时，选择 **Symlink (Recommended)**，不要选择 Copy。
3. 逐项检查 overwrite 摘要：canonical 路径应在 `.agents/skills/`，Claude Code 应显示为 symlink。
4. 当前上游使用 `writing-for-agents`；不要重新选择或手工恢复 `writing-great-skills`。

安装器会更新根 `skills-lock.json`，但不会自动删除旧名称的 lock 项。用编辑器从根 lock 中移除已确认不存在且已改名的 `writing-great-skills` 条目，并先在编辑器中确认 JSON 没有语法错误。

不要运行 `experimental_install` 代替这一步。它只会从当前 lock 向 `.agents/skills/` 恢复，不能为 Claude Code 重建链接，也不会清理冲突根目录。

## 3. 人工验收

这里不设置自动化验收命令。你们使用的是定制过的 Codex / Claude Code 启动方式，真正有意义的信号是日常工作流中的实际行为。

1. 结束已有的 Codex 和 Claude Code session。重新用平时的启动方式，从仓库根目录启动两个全新 session；不要为了验收改用裸 CLI。
2. 在文件浏览器或编辑器中打开 `.agents/skills/ask-matt/SKILL.md` 与 `.claude/skills/ask-matt`。后者应进入同一份内容，而不是另一份目录 copy。对 `code-review` 做同样检查。
3. 在 Codex 中手动输入 `$ask-matt`，再输入 `$code-review`。两者都应被识别为唯一的 skill，不应出现“找不到”、歧义或命中旧内容。`ask-matt` 不会被模型自动选中，这一点是正常的。
4. 在 Claude Code 中手动输入 `/ask-matt`，再输入 `/code-review`。两者都应命中当前项目期望的内容，而不是全局旧 copy 或 plugin 中的旧版本。
5. 若团队平时会从 `deep_research_harness/` 启动客户端，也从那里重复第 3 和第 4 步。这个目录不应再带来第二个同名 skill。

任何一步失败时，记录实际启动命令、工作目录、看到的 skill 内容和报错，再回到第 0 节补充那个启动器暴露的根目录。不要用一次工具输出覆盖这个现场信号。

备份目录保留到至少一次正常的 Codex 与 Claude Code 工作流都通过之后；不要把它当成安装器的临时垃圾自动删除。

## 不要误修 ask-matt

| 现象 | 原因 | 正确处理 |
| --- | --- | --- |
| Codex 自动可用 skill 列表没有 `ask-matt` | 该 skill 明确禁止隐式调用 | 正常；由人输入 `$ask-matt` |
| `$ask-matt` 无法选中 | 同名根目录重复，或显式入口没有正确安装 | 用本手册去重并验证唯一入口 |
| Claude Code 的 `/ask-matt` 不存在 | `.claude/skills/ask-matt` 缺失、断链，或启动器仍暴露旧 plugin/local copy | 修复 symlink，并按日常启动方式人工确认实际来源 |
| 两个客户端显示的 router 内容不同 | 一个入口是旧 copy，另一个是当前 copy | 保留 canonical `.agents`，让 `.claude` 指向它 |

若产品要求模型自动选择 router，那是上游 `ask-matt` 的产品行为变更，不是安装修复：必须同时修改 Claude frontmatter 和 Codex 的 `agents/openai.yaml` policy，并同步发布入口。不要在这个项目的局部 copy 中偷偷改。
