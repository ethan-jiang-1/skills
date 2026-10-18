# Sync 0006: implement-spec / pr / retro 毕业 + resolving-merge-conflicts 删除 + CONTEXT.md→GLOSSARY.md 全线改名

**日期**: 2026-10-05

**上游合并范围**: PR #876 ~ PR #1160（5 个合并 PR：#876 GLOSSARY 改名、#1120 v1.3.0 主体、#1121 v1.3.1 修复，另有 #849/#1160 两个 changeset-release 合并）

**提交跨度**: `c55ee46` → `24fe0ef`（27 个提交，65 个文件，+503/−258）

**版本标签**: v1.3.0、v1.3.1——发版前共清空 13 个 changeset 进 CHANGELOG.md（其中 0005 批次积压 10 个，v1.3.1 清掉最后 1 个）

**本地合入**: `git fetch upstream main` → main 快进到 `24fe0ef` → `git merge main` 并入 ethan（无冲突）。

## 核心主题

0005 结尾"毕业时再评估"的三个 in-progress skill（implement-spec、retro、pr）在本批**全部毕业进入 engineering**，同时上游做了一个反向动作：**删除 `resolving-merge-conflicts`**——理由是"agent 不需要专门 skill 处理 merge/rebase 冲突，没有东西替代它"（docs 页标注 Archived 保留）。第三件事是 **CONTEXT.md 约定全线改名为 GLOSSARY.md**（`GLOSSARY-MAP.md`、`GLOSSARY-FORMAT.md` 同步改名，仓库自己的根 CONTEXT.md 一并 `git mv`），影响 11 个 skill 的正文与描述、docs 页和 README。三件事合成的效果：主流程"实现→收尾"两端各添新工具（implement-spec 并行实现整份 spec、pr 塑形 PR body、retro 复盘改进环境），`#1121` 顺带修掉了 0005 留痕的 ask-matt 滞后措辞，并把 bug 后反思路由到新毕业的 `/retro`。Promoted 集合 25 → 27（+3 毕业、−1 删除）。

## 按文件域拆解

### skills/engineering — 毕业与删除（本批最大的结构性变更）

| 维度 | PR | 变更 | 意义 |
|---|---|---|---|
| `implement-spec` 毕业 | #1120（及毕业前的 #926 后续迭代：`153fc1b`） | in-progress → engineering；毕业前吸收实质更新：目标从 PR 改为**integration branch**（draft PR 只在 tracker 以 PR 收口或用户要求时、首次 merge 后才开）；无 tracker 时提示运行 `/setup-matt-pocock-skills` 而非默认 `gh`；每个 implementer 确认 worktree 基于 integration branch、用 `tdd` 构建、汇报前先 merge integration tip（保证每次 merge 都是 fast-forward） | 主流程实现阶段的**并行替代**：把 tickets 当 task graph，implementer subagent 各自 worktree 跨 ready frontier 并发，收尾一个 `code-review` |
| `retro` 毕业 | #1120（`a7d038f`、`389f5d2`） | in-progress → engineering；`389f5d2` 把它放进**主流程末端**（code-review 之后） | 会话复盘：改进对象是 agent 的**环境**而非代码；机械违规推向 deterministic check（linter/pre-commit/CI），`CODING_STANDARDS.md` 只留给判断题；"完全没有 guardrail 的仓库本身就是一个 finding" |
| `pr` 毕业 | #1120（`a7d038f`） | in-progress → engineering；CREDITS.md 保留（源自 Dex Horthy / Humanlayer 的 show-me） | PR body 模板 skill：Summary（最小可视化：伪代码/call tree/组件树/文件树/Mermaid）+ Evidence（before/after）+ Merge Danger（one-way/two-way door + blast radius）；**model-invoked**，agent 写 PR 时自动触发 |
| `resolving-merge-conflicts` 删除 | #1120（`daa01d8`） | 从插件、README、ask-matt 路由全部移除；docs 页保留并标注 "Archived... Nothing replaces it" | 上游的判断：冲突解决不是"文本问题"的那套纪律已经内化，agent 直接处理即可；这是 promoted 集合少见的"做了又删" |

### skills/ — CONTEXT.md → GLOSSARY.md 改名（#876）

| 维度 | PR | 变更 | 意义 |
|---|---|---|---|
| 约定改名 | #876（`e484a80`、`d80fa0f`、`006a52b`） | `CONTEXT.md`/`CONTEXT-MAP.md` → `GLOSSARY.md`/`GLOSSARY-MAP.md`；`domain-modeling/CONTEXT-FORMAT.md` → `GLOSSARY-FORMAT.md`；仓库自己的根 CONTEXT.md 一并改名；波及 11 个 skill 正文与描述（domain-modeling、grill-with-docs、improve-codebase-architecture、setup-matt-pocock-skills、triage、tdd、diagnosing-bugs、ask-matt、codebase-design 的 DESIGN-IT-TWICE.md、wait-what、pr）+ 全部 docs 页 + README | 概念正名：这个文件本来就是 glossary，旧名 CONTEXT.md 与"context window/context"语义撞车；上游明确迁移指引（旧文件 `git mv` 即可，skill 只认新名） |

### skills/engineering — ask-matt 路由（#1120 #1121）

| 维度 | PR | 变更 | 意义 |
|---|---|---|---|
| 主流程改写 | #1120 | 步骤 3 拆成两条实现路径：`/implement` 逐 ticket（`/clear` 间隔）vs `/implement-spec` 整份 spec 一口气（task graph + frontier 并发 + integration branch）；新增 `/pr`（写 PR 时 model-invoked 自动触发）和步骤 4 `/retro`（主流程闭环）+ context hygiene 补充（retro 要在 clear 前跑，或指向该 session 的 log） | 主流程从"一条道"变成"实现两分支 + 收尾三件套" |
| bug 路由修正 | #1121（`c5b9869`） | "Something's broken" on-ramp：删掉 0005 留痕的滞后措辞（"post-mortem hands off to `/improve-codebase-architecture`"），改为"修完后在同一 session 跑 `/retro` 问什么能预防；真正的发现是缺 seam 时才轮到 `/improve-codebase-architecture`" | **0005 记录的上游不一致就此关闭**；解读层当时的处理（按实际行为记录）被上游追平 |
| 删除 standalone 条目 | #1120 | `/resolving-merge-conflicts` 从 Standalone 清单移除 | 路由图与插件集合一致 |

### 基础设施 / 文档

| 维度 | PR | 变更 | 意义 |
|---|---|---|---|
| changeset 清空 + 发版 | #849 #1160 | 13 个 changeset 并入 CHANGELOG.md（含 0005 批次积压的 10 个），发 v1.3.0/v1.3.1 | 0005 的"新攒 10 个 changeset 未发布"状态结束 |
| writing-docs.md 例外条款 | #1120 | CLAUDE.md/AGENTS.md/.agents/writing-docs.md 新增：**promoted skill 被 outright 删除时，docs 页保留并标注 archived** | 文档工业化的补丁：删除也有标准动作 |
| invocation.md | #876 | "Passive vs active domain work" 一节的 CONTEXT.md 措辞改 GLOSSARY.md | 纯改名随动 |
| docs 页 | #1120 | 新增 implement-spec/pr/retro 三页（86/79/81 行）；resolving-merge-conflicts 页标注 Archived；grill-with-docs/docs 其余页 GLOSSARY 措辞随动 | docs 树镜像 promoted 集合 |

## 对 `_digest/` 的影响

| 文件 | 影响程度 | 说明 |
|---|---|---|
| `skills/engineering/implement-spec.md` | 🔴 | **新增**解读（毕业进 engineering，user-invoked） |
| `skills/engineering/pr.md` | 🔴 | **新增**解读（毕业进 engineering，model-invoked） |
| `skills/engineering/retro.md` | 🔴 | **新增**解读（毕业进 engineering，user-invoked，主流程末端） |
| `skills/engineering/resolving-merge-conflicts.md` | 🔴 | **归档处理**：按上游惯例标注 Archived（不删文件），从索引与路由解读中摘除 |
| `skills/engineering/ask-matt.md` | 🔴 | 主流程两分支 + `/pr` + `/retro` + bug 路由改指 `/retro` + Standalone 删 resolving 条目 |
| `skills/README.md` | 🔴 | 索引：新增三行、删 resolving 行、主流程/共享引擎表随动、`CONTEXT.md`→`GLOSSARY.md` |
| 全部含 `CONTEXT.md`/`CONTEXT-MAP.md` 引用的解读 | 🟡 | 改名随动：system/README、system/skill-anatomy、patterns/subagent-orchestration、patterns/disclosed-reference、patterns/artifact-boundaries、skills/engineering/{domain-modeling,setup-matt-pocock-skills,grill-with-docs,diagnosing-bugs,tdd,ask-matt}、skills/productivity/wait-what |
| `system/invocation-model.md` | 🟡 | promoted 计数与集合构成（25 → 27）如被引用则对齐 |
| `system/skill-anatomy.md` | 🟡 | GLOSSARY 改名随动 |
| `system/design-philosophy.md` | 🟢 | 无直接行为变更；若引用 CONTEXT.md 约定则改名随动 |
| `system/installation.md` | 🟢 | 安装故事未变 |
| 其余 skills/patterns 文件 | 🟢 | 未被本批触及 |

## 对 `_faq_on_digest/` 的影响

| FAQ 条目 | 影响程度 | 说明 |
|---|---|---|
| 01 如何只安装部分 skill | 🟡 | `dependencies.md` 引用 resolving-merge-conflicts（已删除）；CONTEXT 措辞如涉及则随动 |
| 02 太多 skill 会过载吗 | 🟡 | `user-vs-model-invoked-breakdown.md` 引用 resolving-merge-conflicts；promoted 总数 25 → 27 |
| 05 严肃工程师的完整安装 | 🟡 | CONTEXT.md 措辞随动（GLOSSARY.md/GLOSSARY-MAP.md） |
| 07 工程技能迁移到办公场景 | 🟡 | skill-mapping/answer 引用 resolving-merge-conflicts 与 CONTEXT.md 约定 |
| 08 新项目 setup | 🟡 | `what-setup-writes.md` 描述 setup 写 CONTEXT.md，现改为 GLOSSARY.md |
| 03 / 04 / 06 | 🟢 | 未被触及 |

## 对 `_handbook_*` 的影响

（0005 预判的三个对照点在本批到期，逐项审计留痕如下。）

| 0006 变更条目 | 手册层涉及位置 | 结论 | 说明 |
|---|---|---|---|
| implement-spec 毕业 | engineering：manual/README 总表、build.md 3.1 接入点表 + 回看小节、PLAN.md 3.1 | 🔴 **已改**（补做） | build.md 3.1 新增接入点行（与逐张 `/implement` 的对照：编排粒度的并行替代）与"implement-spec"回看小节；README 总表新增症状行 |
| retro 毕业 | engineering：manual/README 总表、ship-run-evolve.md 5.3 接入点表 + 回看小节、PLAN.md 5.3 | 🔴 **已改**（补做） | 5.3 持续改进单元新增接入点行（七个类别、机械/判断二分法）与"retro"回看小节；README 总表新增症状行 |
| pr 毕业 | engineering：manual/README 总表、collaboration.md 6.2 接入点表 + 回看小节、PLAN.md 6.2 | 🔴 **已改**（补做） | 6.2 汇合单元新增接入点行（Summary/Evidence/Merge Danger）与"pr"回看小节；README 总表新增症状行。info-work 手册不覆盖：三个 skill 是代码专用，info-work 只收可迁移的方法论（grill-with-docs、wait-what 一类） |
| resolving-merge-conflicts 删除 | engineering：tutorial/10 冲突表、manual/README 总表、manual/collaboration.md 接入点表 + 回看小节、PLAN.md 6.2 | 🔴 **已改** | 手册把该命令当作可调用入口，读者按手册操作会撞上不存在的命令。四处入口全部改为"无专门命令 + 直接指挥 agent 的方法"并标注移除时点；collaboration.md 的方法论四段（保全兼容意图、绝不 abort 等）保留，标题加"原 `/resolving-merge-conflicts`"并注明方法论不变 |
| GLOSSARY 改名 | engineering：tutorial/02、manual/README、manual/define.md；info-work：tutorial/06、tutorial/README、tutorial/08、manual/README、manual/choose-an-entry.md、PLAN.md | 🔴 **已改** | 两本手册教读者"术语写进 `CONTEXT.md`"，而 skill 现在只认 `GLOSSARY.md`。全部约定引用改名；两本手册**自己的**域文档 `CONTEXT.md`（README 所称"本手册的术语表"）不受影响、保持原名 |
| promoted 集合 25 → 27 | 手册无总数表述 | 🟢 不改 | 手册按单元覆盖方法论，不维护 skill 清单 |

链接完整性：手册中所有指向 `skills/**/SKILL.md` 的相对链接复查后无死链（唯一的死链来源是已删除的 resolving-merge-conflicts/SKILL.md，已在上述四处一并清除）。

## 优先级建议

1. **第一优先**: 新增三篇解读（implement-spec、pr、retro）+ 归档 resolving-merge-conflicts + 更新 `ask-matt.md` 与 `skills/README.md` 索引——promoted 集合变了，索引和路由是读者最先看到的地方
2. **第二优先**: 全线 `CONTEXT.md`→`GLOSSARY.md` 改名随动（digest 与 FAQ）；`invocation-model.md` 计数对齐；FAQ 02/07/08
3. **可选**: 手册层逐项审计（结论写回本记录）；FAQ 01 补注
