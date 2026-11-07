# 本机全局安装与更新策略（既定做法）

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [安装器与运行时调查](./skills-installation-research.md)

2026-09-22 起，本机 Matt skills 的全局层从「旧 checkout + symlink」迁移为**官方 `skills` CLI 的用户级全局安装**。本页是既定做法：以后更新一律按本页的[更新程序](#更新程序以后就按这个来)执行。结论按 `skills@1.7.0` 的源码与实际安装核实；CLI 升级后应重新验证关键路径。

## 当前形态

```text
mattpocock/skills @ GitHub HEAD（上游 main，不是 release）
        │  npx skills add mattpocock/skills -g -a claude-code pi -s <27 个 promoted>
        ▼
~/.agents/skills/<name>/           ← canonical 实体目录（安装器所有）
        ├── Codex 原生读
        ├── DSH 原生读（dsh-skill-filesystem 源码 USER_AGENTS_RANK=500）
        ├── ~/.claude/skills/<name>   → 相对 symlink → Claude Code
        └── ~/.pi/agent/skills/<name> → 相对 symlink → PI
```

- **27 个 promoted skill**（v1.3.0 起为 27：engineering 20 + productivity 7；三个 skill 毕业、`resolving-merge-conflicts` 删除是 1.3.0 的内容。2026-09-22 首次安装时装到 25 个，v1.3.0 版本提交（2026-09-29，tag 与 v1.3.1 同日 2026-10-04）后才同步为 27），清单以上游 `.claude-plugin/plugin.json` 的 `skills` 数组为准；in-progress / misc / deprecated 不装。
- `find-skills`（`~/.agents/skills/` 实体目录）和 `youtube-transcript`（`~/.claude/skills/` 实体目录）是外来户，安装器不碰，保留原状。
- 每个 skill 只有一个物理 `SKILL.md`（canonical 在 `~/.agents/skills/<name>`），其余入口全部是 symlink 且 realpath 归一——这是[安装器与运行时调查](./skills-installation-research.md)确立的安全共存不变量。
- 机制核实（`skills@1.7.0`）：`getCanonicalSkillsDir(global) = ~/.agents/skills`；claude-code 全局目录 `~/.claude/skills`；pi 全局目录 `~/.pi/agent/skills`（与 pi 自身源码 `getAgentDir()` 一致）；`-a` 的合法值是全部 agent key（`Object.keys(agents)`），不要求该 agent 已安装；`-a` / `-s` 都是**空格分隔**，不是逗号。

## 为什么是这条路

- 四个主力 harness（Claude Code、Codex、DSH、PI）都要用。托管 plugin 到 2026-10 覆盖 Claude Code、Codex 两家，仍不覆盖 DSH 和 PI；而且本机要求四个 harness 共用同一份 canonical 实体，托管包做不到。
- 全局层必须**自持**：研究 checkout（mattpocock-skills，含 `_digest` / `_faq_on_digest` / `_handbook_*`）是实验室，会变、可能被删，不能成为生产依赖。symlink 指向任何本地 checkout 的方案出局。
- CLI 从上游 **HEAD** 拉取而非 release，比 plugin 新（plugin 还停在 v1.2.3 时（2026-08 的观察），HEAD 已含未发版的调用机制变更）。
- 官方 CLI、官方更新通道（`skills update -g`）。install-block 现在的首要路线是 managed marketplace，skills.sh 被标注为 manual updates 的兜底；`-g` 的用户级全局形态仍是本机约定，不在 install-block 里。

## 更新程序（以后就按这个来）

1. **一次性修复 npm 缓存权限**（历史 npm bug 留下 root 属主文件，不修则 npx 报 EPERM）：

   ```bash
   sudo chown -R 502:20 ~/.npm
   ```

2. **常规更新**（全部全局 skill 拉到上游 HEAD）：

   ```bash
   npx -y skills@latest update -g -y
   ```

   在第 1 步完成之前，前面加 `npm_config_cache=/tmp/npm-cache-fresh` 绕过坏缓存。

3. **仅当 HTTPS 到 GitHub 不通时**（本机自 0004 时代即如此，报 `Empty reply from server`），给本进程加 SSH 重写：

   ```bash
   GIT_CONFIG_COUNT=1 \
   GIT_CONFIG_KEY_0="url.git@github.com:.insteadOf" \
   GIT_CONFIG_VALUE_0="https://github.com/" \
   npx -y skills@latest update -g -y
   ```

4. **验收**（无断链 + realpath 归一 + 计数）：

   ```bash
   for d in ~/.agents/skills ~/.claude/skills ~/.pi/agent/skills; do
     find "$d" -maxdepth 1 -type l | while read -r l; do [ -e "$l" ] || echo "BROKEN: $l"; done
   done
   realpath ~/.claude/skills/tdd/SKILL.md ~/.pi/agent/skills/tdd/SKILL.md ~/.agents/skills/tdd/SKILL.md
   # 三行输出应完全相同；目录计数应为 28 / 29 / 27（含外来户：.agents 多 find-skills，.claude 多 find-skills 和 youtube-transcript）
   ```

5. **上游新增或毕业 skill 时**：对照上游 `plugin.json` 的 `skills` 数组，用原命令补装新名字（注意 `-s` 空格分隔）：

   ```bash
   GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0="url.git@github.com:.insteadOf" \
   GIT_CONFIG_VALUE_0="https://github.com/" \
   npm_config_cache=/tmp/npm-cache-fresh \
   npx -y skills@latest add mattpocock/skills -g -y -a claude-code pi -s <新名字>
   ```

6. **上游改名或删除时**：移除旧名字，不留 alias（与[修复手册](./repair-codex-and-claude-code-skills.md)同一不变量）：

   ```bash
   npx -y skills@latest remove -g -y <旧名字>
   ```

## 不变量（违反任何一条就是这个布局被破坏了）

- 每个 skill 名只有一个物理 `SKILL.md`：`~/.agents/skills/<name>`；其余入口全是 symlink。
- **不装 Claude Code plugin**——会与本层同名双宿主（install-block："pick one"）。
- **`-a` 不含 codex**——其全局目录 `~/.codex/skills` 与 `~/.agents/skills` 会双暴露给 Codex，触发"裸名称选不中"。
- 研究仓库与本层**零耦合**：可在任何时间删除或改名 mattpocock-skills，全局层不受影响。反向也成立：更新全局层不需要碰研究仓库（它的上游同步照旧走自己的 git 流程，见 `_digest/_change_log/`）。
- 个人 skill（本机全局层里的 `find-skills`、`youtube-transcript` 这类不属于上游 promoted 集合的外来 skill）想全局用时，同样 `add -g` 安装拷贝，不构成对研究仓库的依赖。

## 本次迁移存档（2026-09-22）

- 清除 `~/.claude/skills` 与 `~/.agents/skills` 中指向 grillme-skills 的 70 个旧 symlink；grillme-skills checkout 删除（工作区干净、HEAD 为已推送的 `64b9b8e`、无独有内容；当时的 `_ethan_skills` 已存在于研究仓库，该目录后来于 2026-10 删除）。
- 以 `skills@1.7.0` 全局安装 25 个 promoted（symlink 模式），source `mattpocock/skills`，agents 为 claude-code 与 pi。
- 验收通过：三目录计数 26 / 27 / 25；tdd 三入口 realpath 归一；DSH 会话目录实时恢复 model-invoked skill（DSH 只向模型展示 model-invoked skill，14 个 user-invoked 已装但不出现在模型目录，属预期）。
- **项目层清扫（同日）**：扫描 home 全部顶层目录后清理历史安装残留——删除 7 个项目里 144 个指向已退出全局层的名字的死链（in-progress 6 个、misc 4 个、旧名 writing-great-skills 等）；删除三处 0002 时代的 Matt 副本（`ZZ_projects_extra2/ai_deerflow_deep_research` 嵌套 `deep_research_harness` 的 `.agents`（22 实体）与 `.claude`（22 symlink）两目录、`ai_dev_harness_paper/.agents/skills` 的 22 个实体——混合目录逐项摘除，保留其 13 个自有研究 skill）；删除 5 个纯 Matt 的旧 `skills-lock.json`（ai_study_rsi、ZZ…deep_research ×2、ai_dev_harness_paper、ai_tool_deepresearch）。424 个指向 canonical 的项目级活链接保留（realpath 归一无害）。`ait_exam_docker` 三个已提交的 writing-great-skills 死链已在工作区删除，待该项目自行 commit；其余项目中被 git 跟踪的 lock 删除同理。
