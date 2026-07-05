# setup-matt-pocock-skills

## 一句话

**一次性配置**——在每个 repo 中为 engineering skill 搭建 issue tracker、triage labels、和领域文档的布局。其他 skill 运行前的先决条件。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：无
- 一个 repo 只跑一次

## 核心机制

这是一个 **prompt-driven** 的配置向导，不是确定性的脚本。它分五步：

1. **Explore** — 探查 repo 的当前状态（git remote、有无 CLAUDE.md/AGENTS.md、有无 CONTEXT.md、有无 docs/adr/、有无 `.scratch/`）
2. **Present and ask** — 一次一个问题，带 explainer（假设用户不知道这些术语的意思）：
   - **A: Issue tracker** — GitHub（gh CLI）、GitLab（glab CLI）、本地 markdown、还是其他。如果是 GitHub/GitLab，追问是否把外部 PR 当作 triage surface。
   - **B: Triage label vocabulary** — 五个标准角色名映射到 repo 实际使用的 label 字符串。
   - **C: Domain docs** — 单上下文还是多上下文（monorepo）。
3. **Confirm and edit** — 给用户看草稿，允许修改。
4. **Write** — 编辑 `CLAUDE.md` 或 `AGENTS.md`（选已存在的那个），写入 `## Agent skills` 块。然后创建 `docs/agents/issue-tracker.md`、`docs/agents/triage-labels.md`、`docs/agents/domain.md`。
5. **Done** — 告诉用户哪些 skill 现在会读这些文件。

## 设计意图

`setup-matt-pocock-skills` 是整个 engineering 体系的**根依赖**。`triage`、`to-issues`、`to-prd`、`code-review` 都有硬依赖指向它——没有它产出的配置文件，它们不知道 issue 在哪、label 叫什么。

关键设计选择：
- **不是脚本，是对话**——explore、present、confirm、write。不假设 repo 的状态。
- **一次一个问题**——不把三个配置 dump 在一起。每个 section 先解释这是什么、为什么需要、选不同的后果，再让用户选。
- **只编辑已存在的文件**——不创建 `AGENTS.md` 如果 `CLAUDE.md` 已存在（反之亦然）。
- **Issue tracker 模板包含完整的操作手册**——不只是 "issues 在 GitHub"，而是 gh CLI 的完整 cheatsheet（create、read、list、comment、label、close、wayfinding 等）。

## 依赖关系

- **依赖**：自身的 5 个 seed template 文件（disclosed reference）
- **被依赖**：`triage`、`to-issues`、`to-prd`、`code-review`（硬依赖）
- **独立可用**：是。设计为独立运行。

## 关键洞察

1. **它是整个体系唯一的"安装步骤"**。除了 symlink（把一个目录链接到 `~/.claude/skills/`），这是唯一需要"跑一次才能用"的步骤。其他 skill 没有安装过程。
2. **Issue tracker 模板里的 wayfinding 操作说明了这个体系设想了更大的工作流**——包括子 ticket、blocking link、frontier、claim、resolve 等操作。这些不在当前 skill 集中，但 setup 已经在为它们准备土壤。
3. **"assume the user does not know what these terms mean"** 这个姿态很重要。它不是把技术术语丢给用户，而是每个 section 开头先教。这让非技术用户也能配置。
