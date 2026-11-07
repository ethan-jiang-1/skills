# setup-matt-pocock-skills

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/setup-matt-pocock-skills/SKILL.md)

## 一句话

**一次性配置**——在每个 repo 中为 engineering skill 搭建 issue tracker、triage labels、和领域文档的布局。其他 skill 运行前的先决条件。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：无
- 一个 repo 只跑一次

## 核心机制

这是一个 **prompt-driven** 的配置向导，不是确定性的脚本。它分五步：

1. **Explore** — 探查 repo 的当前状态（git remote、有无 CLAUDE.md/AGENTS.md 及其中是否已有 `## Agent skills` 块、有无 GLOSSARY.md/GLOSSARY-MAP.md **以及 legacy 的 `CONTEXT.md` / `CONTEXT-MAP.md`**、有无 docs/adr/、有无 `docs/agents/`、有无 `.scratch/`），并检查两个会改变向导分支的信号：**`triage` skill 是否已安装**（决定 Section B 是否执行）和 **monorepo 信号**（`pnpm-workspace.yaml`、package.json 的 workspaces、有 src/ 的 packages/*）。
2. **Present and ask** — 每个 section **先给推荐答案**（用户一个字就能接受），只在选择真正分叉时才给一行 explainer。整节在探索阶段已确定时直接跳过：
   - **A: Issue tracker** — GitHub（gh CLI）、GitLab（glab CLI）、本地 markdown、还是其他。"PRs as a request surface" 在模板中默认关闭。选 GitHub/GitLab 时还要求 remote 可达：没有指向该 host 的 remote 就先拿到 URL 并 `git remote add origin`，直到 `gh repo view` / `glab repo view` 能打印项目，否则停下来说缺什么（2026-10 #1228）。
   - **B: Triage label vocabulary** — **`triage` 未安装则整节跳过**。安装时只问一个问题（"Do you want to keep the default triage labels? (recommended: yes)"）。triage 的五个角色定义在 `triage/SKILL.md`；seed template（`triage-labels.md`）承载的是角色到标签的映射表。
   - **C: Domain docs** — **默认 single-context**（根目录一个 GLOSSARY.md + docs/adr/），不提问；只有发现 monorepo 信号才提供多上下文选项。
3. **Confirm and edit** — 给用户看草稿，允许修改。
4. **Write** — 编辑 `CLAUDE.md` 或 `AGENTS.md`（优先已存在的那个；两者都不存在时问用户要创建哪一个），写入 `## Agent skills` 块。**如果该块已存在，就地更新而不是追加重复**——不要覆盖用户对周围 section 的编辑。然后创建 `docs/agents/issue-tracker.md`，`docs/agents/triage-labels.md` 条件性创建（依赖 triage 安装）、`docs/agents/domain.md`。如果 Section B 在 GitHub/GitLab 上跑过，还要用 `gh label create` / `glab label create` 把配置里缺的标签真的建出来（#1197）；发现 legacy `CONTEXT.md` 时提供 `git mv` 到 `GLOSSARY.md`（#1228）。
5. **Done** — 告诉用户哪些 skill 现在会读这些文件。

## 设计意图

`setup-matt-pocock-skills` 是整个 engineering 体系的**根依赖**。`triage`、`to-tickets`、`to-spec`、`code-review`、`implement-spec` 都需要它产出的配置文件——没有它们，这些 skill 不知道 issue 在哪、label 叫什么；未配置时它们不会硬失败，而是让 agent 请人先跑一次 setup。

关键设计选择：
- **不是脚本，是对话**——explore、present、confirm、write。不假设 repo 的状态。
- **推荐答案前置**——每个 section 先给推荐答案，用户一个字就能接受；只有真正分叉的选择才补充简短解释。
- **条件跳过**——triage 没装就跳过整节、单上下文就默认不问。配置摩擦显著降低：常见情况（单上下文、无 triage）只需要几次快速确认。
- **优先编辑已存在的那个文件**——`CLAUDE.md` 优先，其次 `AGENTS.md`；两者都不存在时问用户要创建哪一个，绝不两个都建。
- **Issue tracker 模板包含完整的操作手册**——不只是 "issues 在 GitHub"，而是 gh CLI 的完整 cheatsheet（create、read、list、comment、label、close、wayfinding 等）。

## 依赖关系

- **依赖**：自身的 seed template 文件（disclosed reference）
- **被依赖**：`triage`、`to-tickets`、`to-spec`、`code-review`、`implement-spec`（都需要它产出的配置文件；未配置时它们会提示人去跑一次 setup，不会硬失败）；`wayfinder`（软依赖——未配置 tracker 时回退到本地 markdown）
- **独立可用**：是。设计为独立运行。

## 关键洞察

1. **它是项目初始化，不是 skill 安装。** 分发机制让 harness 发现 skill；这个向导让 skill 发现 repo 的 tracker、label 和文档约定。
2. **Issue tracker 模板是多个流程共享的操作契约**——子 ticket、blocking link、frontier、claim、resolve 等语义只定义一次，`wayfinder`、`triage` 和 ticket flow 共同读取。
3. **向导根据环境缩短对话。** 能探查的事实直接读取，常见情况采用推荐值，只有真正的项目决定才交给用户。
