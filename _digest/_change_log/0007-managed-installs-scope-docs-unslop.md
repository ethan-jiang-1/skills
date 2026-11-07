# Sync 0007: v1.3.2 — managed installs first + SCOPE 治理层 + docs unslop + 全批 skill 微调

**日期**: 2026-11-07

**上游合并范围**: PR #1168 ~ PR #1341（12 个合并 PR；20 条 changeset 进 CHANGELOG；另有 #1161 发版提交）

**提交跨度**: `24fe0ef` → `d1478fc`（51 个提交，72 个文件，+1282/−631；2026-10-05 ~ 2026-10-29）

**版本标签**: v1.3.2（release commit `d1478fc`）。注意：上游 main 在本批之后还有 3 个未发版提交（#1342、#1363、#1316），不在本次窗口内，留待 0008。

**本地合入**: `git fetch upstream --tags`（只 `fetch main` 不带 annotated tag，v1.3.2 需显式取）→ `git checkout main && git merge --ff-only v1.3.2^{}` → `git checkout ethan && git merge main`（无冲突，合并提交 `b757b25`）。

## 核心主题

这批更新的主线是「**把分发和治理从散文变成约束**」，外加一次全站文档的文字清理。三件事叠加：

1. **安装故事从“两种哲学”改成“按 harness 的更新能力排序”**。旧故事按所有权分叉（托管 plugin vs 可编辑文件），新故事按能否自我更新分叉：能自动更新的走 managed route，不能的才落到 skills.sh 并标注 "manual updates"。Claude Code 用官方 marketplace，Codex/Copilot/VS Code 改用本仓库自己的 marketplace，Gemini 走复制安装。ADR 0002 追加两段 Update 记录 Codex 约束失效与 2026-10-08 的 managed-first 决策。
2. **第一次有治理层**。`SCOPE.md` 立提案双重门槛（真实会话里观测到的失败 + 不违反既定哲学），`CONTRIBUTING.md` 配套，`.out-of-scope/` 为每个被拒绝的概念留一份记录，issue forms 与两个 workflow 把“缺信息就追问、按种类分流”自动化，`docs/agents/triage-labels.md` 把仓库自己的标签映射写下来。这是“把不做也写成可引用文件”的一层新知识。
3. **docs 全量 unslop（#1168）**：28 个既有 docs 页改写，加 1 个新页。目标是去 LLM 味：拆长句、删修辞、去掉“这不是 X，而是 Y”的铺垫。已归档的 `resolving-merge-conflicts` 页也被改写。

skill 层的微调（约 15 个）可以分成四簇：**证据严密化**（diagnosing-bugs 的强制变异 diff、implement 的 ticket fetch、tdd 的 seam 代价、teach 的路径锚定）、**全新 context window**（#1341 的八个 dispatch 点）、**tracker 正确性**（setup、to-tickets、wayfinder 的 sub-issue/blocking/glab 修复）、**路由与措辞**（ask-matt 先读 SKILL.md、grilling 的 yes 语义）。

结构变化只有一处：`chief-of-staff` 进入 in-progress。Promoted 集合仍是 27（engineering 20 + productivity 7），无毕业、无删除、无改名。

## 按文件域拆解

### skills/engineering — 行为变更

| Skill | PR | 变更 | 意义 |
|---|---|---|---|
| `ask-matt` | #1194 | 正文新增一句：在断言某 skill 做什么、或建议跳过某步之前，先读它的 SKILL.md | router 不再相信自己的一行摘要；这是对“路由图会滞后”的正式防御 |
| `code-review` | #1208 | 搜索仓库里所有 standards 文件，`CODING_STANDARDS.md` / `CONTRIBUTING.md` 存在时必须进清单；两个 sub-agent 改为**前台并行**并消费返回的报告；tracker 文档不再硬编码路径 | 标准来源从“认两个文件名”变成“扫描 + 保底”；前台化让父流程真的拿到两份报告 |
| `diagnosing-bugs` | #1209 | Phase 5 新增：如果 red 是强制变异造出来的，先 `diff` 原始副本证明变异落地，再相信这个失败 | 修“改了文件但没生效，失败测试其实来自别处”的假阳性 |
| `implement` | #1189 #1196 | `tdd` / `code-review` 改用 Skill tool 措辞；传入 ticket 引用时先 fetch 并报出标题，引用有歧义就问 | 与 #878 的调用规范对齐；开工前先证明拿的是哪张票 |
| `implement-spec` | #1341 | 每个 subagent 以全新 context window 启动 | 与“fork 父对话”划清界限 |
| `research` | #1341 | 后台 agent 同样全新 context window | 同上 |
| `codebase-design` | #1341 | `DESIGN-IT-TWICE.md` 的 3+ 设计 subagent 各起新窗口 | 同上 |
| `improve-codebase-architecture` | #1341 | 探索 sub-agent 新窗口 | 同上 |
| `wayfinder` | #1181 #1341 | map/ticket 不再打 `ready-for-agent`（`wayfinder:` 标签是唯一标签）；交叉引用只用真实 issue id；research 分支只 push 不开 PR；解 ticket 时按 `wayfinder:<type>` 标签判类型 | 决策地图与实现队列的边界更干净；占位 id 会自动链错 issue |
| `setup-matt-pocock-skills` | #1187 #1197 #1228 | 写 GitHub/GitLab tracker 前先确保 remote 可达（不可达就停下来说缺什么）；发现 legacy `CONTEXT.md` 时提供 `git mv` 到 GLOSSARY；自动补建缺失的 triage label；GitHub/GitLab 模板批量修复：sub-issue 命令、原生 blocking、open blocker 计数、close 前先 comment、external PR 列表、`gh issue view --json` / `glab -O json` | setup 从“写配置文档”变成“把 tracker 真的接通” |
| `tdd` | #1192 | 每个候选 seam 附一行“能抓到什么、漏掉什么” | seam 选择从靠猜变成有代价对照 |
| `to-tickets` | #1188 | ticket 成为源 issue 的 sub-issue；blocker 用原生边时省略 `## Blocked by` | 子 issue 成为一等结构，模板不再重复表达同一条边 |
| `wizard` | #1198 #1237 | `template.sh` 大修：`ask` 走 Readline（方向键可用）、`.env` 单引号写入、`_existing` 解双引号、stage 在 `run_wizard` 内跑、EOF 处理、opener 警告 | 模板 bug 批量修，wizard 的“library 固定”承诺才成立 |

### skills/productivity — 行为变更

| Skill | PR | 变更 | 意义 |
|---|---|---|---|
| `grilling` | #1193 | 每个问题按“yes 等于接受推荐答案”来措辞 | 消除“同意却要答 no”的歧义 |
| `handoff` | #1184 | 明确临时目录：`$TMPDIR`，否则 `/tmp`；Windows 用 `%TEMP%`；并报告最终路径 | agent 不再猜临时目录 |
| `teach` | #1183 | workspace 路径（`./lessons/` 等）从运行 `/teach` 的目录解析，只有 `*-FORMAT.md` 从 skill 目录解析；quiz 正确答案位置随机 | 修“工作区写进 skill 目录”；顺序不再泄露答案 |

### 基础设施 / 治理 / 文档

| 维度 | PR | 变更 | 意义 |
|---|---|---|---|
| 治理层 | #1179 #1170 #1169 | 新增 `SCOPE.md`、`CONTRIBUTING.md`、`.out-of-scope/`（7 个文件，其中 6 个新增）、`.github/ISSUE_TEMPLATE/{bug,idea,config}.yml`、`needs-info.yml` / `triage-label.yml` 两个 workflow、`docs/agents/triage-labels.md`；`CLAUDE.md` 增加 "Agent skills / Triage labels" 段 | 拒绝也有记录；“缺信息”与“按种类分流”变成流程 |
| 安装故事 | #1195 #1218 #1169（README 部分） | README 改为 managed-first，并按 harness 分路（Claude Code / Codex / Copilot CLI / VS Code / Gemini CLI / skills.sh）；`.agents/install-block.md` 从 41 行扩到 105 行，含每条路径是否自动更新与验证日期；ADR 0002 追加 2026-10-07 与 2026-10-08 两段 Update；`CLAUDE.md` 的安装规则同步 | 分发故事从“两条哲学”变成“按更新能力排序” |
| docs unslop | #1168 | 28 个既有 docs 页改写 + 1 个新页 | 去 LLM 味，纯文字质量 |
| 拒绝记录 | #1190 #1240 | 新增 `subagent-recursion.md`（递归归 harness，不归 skill）、`lazy-load-writing-for-agents.md`（retro 常载 writing-for-agents）等 out-of-scope 条目 | 把“为什么不做”固定下来，避免重复讨论 |
| 发版 | #1161 | CHANGELOG 收 20 条 patch change，发 v1.3.2；plugin.json / package.json 同步 1.3.2 | 0005 积压的 changeset 已清空，版本节奏恢复 |

### skills/in-progress — 新增（未 promoted）

| Skill | PR | 内容 | 解读处理 |
|---|---|---|---|
| `chief-of-staff` | #1194 起步，#1304 定形 | 单会话长目标协调者：所有工作交给 subagent 以保护主 context，用后台 agent 保持与用户对话；记忆存进一个跨 session 的 wiki（`index.md` + 每主题一页，ingest/query/lint），每条断言带日期，关于代码的断言引用它成立时的 commit | 不 promoted，不影响解读覆盖；毕业时再评估 |

## 对 `_digest/` 的影响

| 文件 | 影响程度 | 说明 |
|---|---|---|
| `system/installation.md` | 🔴 | 整页重写：“两种分发路径 / 两种所有权模式”已不成立；改为 managed-first 的六条路线表、新命令、更新语义（自动 vs 手动），并修正 marketplace 的定位（不再是 fallback，而是除 Claude Code 外的主路径） |
| `system/design-philosophy.md` | 🟡 | 新增治理层一节：SCOPE / out-of-scope 把“不做”写成可引用知识；安装故事的主轴从“所有权”变成“更新能力”，值得记一句 |
| `patterns/subagent-orchestration.md` | 🟡 | 补 #1341：每个 dispatch 点都要求全新 context window，fork 会继承父上下文、恰好抵消 subagent 的意义（Codex 默认 fork） |
| `skills/engineering/ask-matt.md` | 🟡 | 路由纪律新增“先读 SKILL.md 再断言”；设计意图可补“router 的摘要会滞后” |
| `skills/engineering/code-review.md` | 🟡 | 标准来源改为“扫描仓库 + 两个必进文件”；sub-agent 前台化 |
| `skills/engineering/diagnosing-bugs.md` | 🟡 | Phase 5 补强制变异 diff |
| `skills/engineering/implement.md` | 🟡 | 引用的 body 已过时（旧的 `/tdd` 措辞、无 ticket fetch），需更新引文与流程 |
| `skills/engineering/implement-spec.md` | 🟡 | 补“每个 subagent 全新 context window” |
| `skills/engineering/setup-matt-pocock-skills.md` | 🟡 | 补 remote 可达性前置、legacy `CONTEXT.md` 的 `git mv`、自动补建 label、tracker 模板修复 |
| `skills/engineering/tdd.md` | 🟡 | seam 的 catch/miss 一行说明 |
| `skills/engineering/to-tickets.md` | 🟡 | sub-issue 与“原生 blocker 时省略 `## Blocked by`” |
| `skills/engineering/wayfinder.md` | 🟡 | 不打 triage 标签、只用真实 id、research 不建 PR、按 label 判类型 |
| `skills/engineering/wizard.md` | 🟡 | `template.sh` 的修复项（引号、readline、EOF）值得列一句，说明模板承诺开始兑现 |
| `skills/productivity/grilling.md` | 🟡 | 问题措辞规则：yes = 接受推荐 |
| `skills/productivity/handoff.md` | 🟡 | 临时目录的具体解析顺序 |
| `skills/productivity/teach.md` | 🟡 | workspace 路径锚定 + 答案位置随机 |
| `system/invocation-model.md` | 🟢 | 集合规模与调用方式均未变（27） |
| `system/skill-anatomy.md` | 🟢 | 未触及 |
| `skills/engineering/retro.md` | 🟢 | #1240 只新增 out-of-scope 记录，skill 正文未变 |
| `skills/engineering/resolving-merge-conflicts.md` | 🟢 | 只有上游 docs 页被 unslop；本地归档页是冻结的历史解读，不随上游文档改写 |
| 其余 skills / patterns / system 文件 | 🟢 | 未被本批触及 |

## 对 `_faq_on_digest/` 的影响

| FAQ 条目 | 影响程度 | 说明 |
|---|---|---|
| 04 正确的安装方式 | 🔴 | “两条路径”与旧命令 `claude plugins install mattpocock-skills` 已过时；改为 managed-first 的六条路线，并说明谁能自动更新、谁要手动 |
| 05 严肃工程师的完整安装 | 🔴 | 同上；`vs-minimal.md` 的三列表（Claude Code plugin / `npx skills`）也要按新路线重画 |
| 06 如何更新全局与项目 skill | 🔴 | 整篇的“方式一 / 方式二 / 方式三”以旧两路为骨架；Codex/Copilot 现在有 managed 路线，更新语义不同；`personal-global-setup.md` 的 npx 全局形态仍成立，但“另外两条路线”的描述要改 |
| 01 如何只安装部分 skill | 🟡 | 部分安装现在只在 skills.sh 路径成立；plugin 路线是整包，且 managed 路线不止 Claude Code。表与命令需改 |
| 08 新项目 setup | 🟡 | setup 现在会补建 triage label、迁移 legacy `CONTEXT.md`；`what-setup-writes.md` 要补这两项 |
| 02 太多 skill 会过载吗 | 🟢 | promoted 仍 27；`user-vs-model-invoked-breakdown.md` 的快照仍成立 |
| 03 / 07 / 09 / 10 / 11 / 12 | 🟢 | 结论或口径不依赖本次变更 |

## 对 `_handbook_*` 的影响

| 变更条目 | 手册层涉及位置 | 结论 | 说明 |
|---|---|---|---|
| 安装故事重写 | engineering：`tutorial/00-start-here.md` 的 0.5 安装表；info-work：`tutorial/00_start-here.md` 的“想实际调用 skill 时，安装一次”表 | 🔴 **已改** | 两处都写着旧命令 `claude plugins install mattpocock-skills` 和“两条路线二选一”。读者按手册操作会装不上或误解更新语义。改为 managed-first 的按 harness 选择，并保留 skills.sh 作为手动更新路径 |
| 治理层（SCOPE / out-of-scope / issue forms） | 两本手册 | 🟢 不改 | 这是上游仓库自身的收件规则，不改变读者使用 skill 的方法论；手册没有引用这些文件 |
| docs unslop | 两本手册 | 🟢 不改 | 手册不镜像 upstream docs 页正文 |
| code-review 搜 standards 文件 + 前台 sub-agent | engineering：`manual/verify.md` 的 code-review 单元 | 🟢 不改 | 手册描述的是“两条轴分开、项目标准覆盖 smell baseline”的方法论，不写死文件名或 sub-agent 调度细节 |
| diagnosing-bugs 强制变异 diff | engineering：`manual/verify.md`、`ship-run-evolve.md` 的 diagnosing-bugs 单元 | 🟢 不改 | 手册停在“先 red 再修”的抽象层，未描述怎么造 red |
| #1341 全新 context window | engineering：`manual/build.md`、`collaboration.md` 的 subagent 段落 | 🟢 不改 | 手册讲“派子代理”的时机与产物，不承诺 fork/新窗口的机制 |
| handoff 临时目录具体化 | engineering：`manual/build.md` 第 372 行；info-work：`manual/task-and-brief.md` 第 301 行 | 🟢 不改 | 手册写“操作系统临时目录”，与新措辞一致，只是上游更具体 |
| teach 工作区路径锚定 | info-work：`tutorial/05_learn-a-domain-over-time.md` | 🟢 不改 | 手册要求“在专属学习工作区运行 `/teach`”，与新行为一致 |
| to-tickets sub-issue / wayfinder 标签纪律 | engineering：`manual/design-and-plan.md`、`ship-run-evolve.md` 的 tracker 段落 | 🟢 不改 | 手册描述 ticket 的切法与依赖语义，不写 tracker 命令 |
| grilling 的 yes 语义 | 两本手册 | 🟢 不改 | 措辞规则属于 skill 内部；手册只描述逐轮 frontier 访谈 |
| promoted 集合 27 | 两本手册 | 🟢 不改 | 手册按方法论单元覆盖，不维护 skill 清单 |

链接完整性：两处改过的安装表仍指向仓库根 `README.md#installation-30-second-setup`，链接有效；其余手册链接未受影响。

## 优先级建议

1. **第一优先**：重写 `system/installation.md`；更新 FAQ 04 / 05 / 06；改两本手册的安装表（已在本次完成）。这四处是读者会直接照着做错的地方。
2. **第二优先**：13 篇 skill 解读的定点更新，加上 `system/design-philosophy.md` 补治理层、`patterns/subagent-orchestration.md` 补 fresh context；FAQ 01 / 08。
3. **可选**：`wizard.md` 的模板修复补注；`_change_log/README.md` 的目录树与惯例说明（已在本次完成）。

（本次同步中以上各项已全部完成。）
