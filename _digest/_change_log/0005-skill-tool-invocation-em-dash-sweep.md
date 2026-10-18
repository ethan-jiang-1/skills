# Sync 0005: Skill tool 调用规范化 + em-dash 全仓清除 + 三个新 in-progress skill

**日期**: 2026-09-22

**上游合并范围**: PR #878 ~ PR #1092（12 个已合并 PR，编号中间有空洞）

**提交跨度**: `8b78b53` → `c55ee46`（47 个提交，119 个文件，+1446/−1106）

**版本标签**: 无 release——版本仍为 v1.2.3，本区间新攒了 10 个 changeset 未发布

**本地合入**: 重新配置 `upstream` remote（SSH）→ `git fetch upstream main` → main 快进到 `c55ee46` → `git merge main` 并入 ethan（唯一冲突 `.gitignore`：本地 `.codewhale` vs 上游 `.claude`，两者都保留）。

## 核心主题

这一批是「**调用机制规范化 + 全仓排版统一 + 孵化新血**」，三件事叠在一起：

1. **#878 把跨 skill 依赖的措辞从 `/skill`-style 散文统一为显式的 "Call the Skill tool with 'name'"**——命名工具比"祈祷模型把斜杠名读成命令"命中率更高，而且去掉 Claude Code 特有的 `/` 前缀后反而更 harness-neutral。
2. **#880 紧接着修了 #878 放大的 bug**：五个 skill（to-spec、wayfinder、to-tickets、triage、code-review）的 setup 前置被 #878 改写成了字面的 Skill tool 调用，但 `setup-matt-pocock-skills` 是 user-invoked，机制上任何 skill 都够不着它。全部改写为"告诉用户去跑"；`diagnosing-bugs` 的 post-mortem hand-off（同样是调 user-invoked 的 `improve-codebase-architecture`）干脆整体删除。
3. **em-dash 全仓清除（#879 #905）**：所有 prose 里的 `—` 按语境改写为逗号/冒号/句号/括号，并写进 CLAUDE.md 成为正式写作规则——这解释了为什么本批 119 个文件里几乎每个 SKILL.md 和 docs 页都有 diff，其中绝大多数是纯排版。
4. **三个新 in-progress skill**：`implement-spec`、`retro`、`pr`——均未 promoted，不影响解读覆盖，但值得留意毕业动向。

Promoted 集合零变化：没有毕业、删除或改名，仍是 25 个（engineering 18 + productivity 7；0003 毕业三个 skill 后即为此规模，0002 记录的 22 正确；0003 毕业两个、新增 wait-what 后为 25）。

## 按文件域拆解

### skills/ — 调用机制（本批最重要的行为变更）

| 维度 | PR | 变更 | 意义 |
|---|---|---|---|
| Skill tool 措辞标准化 | #878 | 约 12 个 SKILL.md 中所有 operative 的跨 skill 调用改为 `Call the Skill tool with "name"`；两个 skill 的步骤改为 `Call the Skill tool twice, for X and Y`（一次调用只吃一个 skill）；`.agents/invocation.md` 新增 "Dependencies between them" 一节成文 | 依赖表达从符号暗示变成显式工具调用 |
| user-invoked 不可达修复 | #880 | to-spec / wayfinder / to-tickets / triage / code-review 的 setup 前置改为 "tell the user to run `/setup-matt-pocock-skills`"；`invocation.md` 补 carve-out 段：Skill tool 约定只对 model-invoked 目标成立 | 修复 #453——#878 把旧的软措辞改硬时没检查调用方向，让失败更可靠地发生 |
| diagnosing-bugs 删 post-mortem hand-off | #880 | Phase 6 从 "Cleanup + post-mortem" 收缩为 "Cleanup"：删掉"修复后问什么能预防这个 bug，架构问题就 hand off 给 improve-codebase-architecture"整段 | 同样是调 user-invoked skill，且发生在无人值守的修 bug 流程里；实践中极少触发，删比软化好 |
| grilling 问题间 HR | #917 | 同一轮的问题之间加 `---` 分隔线 | 输出格式变更：一轮 13 问不再糊成一坨 |
| wait-what 多上下文 | #904 | 正文加 "follow `CONTEXT-MAP.md` to the right one if the repo has more than one" | 修 bug：多 CONTEXT.md 的仓库之前会读错文件 |
| YAML frontmatter 加引号 | #911 | 6 个 SKILL.md（code-review、setup、to-spec、writing-fragments、writing-shape、wait-what）的 description 含未加引号的冒号，统一加引号 | 修 YAML 解析 bug |
| grill-me / grill-with-docs 一行正文 | #878 | `Run a /grilling session.` → `Call the Skill tool with "grilling".`；grill-with-docs 同理（twice, for "grilling" and "domain-modeling"） | thin-wrapper 的调用语句也标准化 |

### skills/in-progress — 新增三个（未 promoted）

| Skill | PR | 内容 |
|---|---|---|
| `implement-spec` | #926 | user-invoked。把 spec + tickets 当 task graph 实现：exploration subagent 存笔记、implementer subagent 各自 worktree/branch 后台并发、merger subagent 合回 PR branch、frontier 推进再派新的 implementer |
| `retro` | #1083 及前置 | user-invoked。对 coding session 做回顾，七个改进类别（Navigation、Automated checks、Coding standards、Global AGENTS.md、Tool economy、No-ops、Information access）；机械违规推向 deterministic check（linter 规则/pre-commit/CI），CODING_STANDARDS.md 只留给判断题 |
| `pr` | #1092 | 写 PR body 的模板 skill：Summary（图/diff-sketch）+ Evidence（before/after 对照）+ Merge Danger（one-way/two-way door、blast radius）。credits 标注源自 Humanlayer 的 show-me |

### 基础设施 / 文档

| 维度 | PR | 变更 | 意义 |
|---|---|---|---|
| em-dash 全仓清除 | #879 #905 及后续 | 所有 prose 的 `—` 按语境改写；CLAUDE.md/AGENTS.md 新增正式规则："No em-dashes anywhere in this repo's prose... never do a blind character substitution" | 排版统一 + 成为写作约束；本地下层文件不受此规则约束 |
| docs 页删节 | #891 | grill-with-docs 的 docs 页删掉 "It assumes one writer" 小节（多写者状态漂移的讨论） | docs 页内容收束 |
| link-skills 排除 misc | #1025 | `scripts/link-skills.sh` 不再把 `misc/` 链进本地 skill 目录（deprecated 早已排除） | "本地开发可见集合"缩小到 engineering + productivity + in-progress |
| invocation.md 成文 | #878 #880 | 新增 "Dependencies between them" 一节：Skill tool 措辞、一次一 skill、operative vs router prose 之分、user-invoked carve-out | 跨 skill 调用约定第一次有了 single source of truth |
| docs re-sync 的自我修正 | #878 | e3e547b 给两个 docs 页做了 re-sync，da2cb7d 随即 revert——逐字引用 SKILL.md 并叙述"现在 X 取代 Y"正是 writing-docs.md 反对的实现叙述 | 上游自己示范了"docs 页不复述 SKILL.md"的边界 |

### 值得记录的上游不一致

`ask-matt` 的 SKILL.md 在 "Something's broken" on-ramp 里仍写着 "Its post-mortem hands off to `/improve-codebase-architecture`"——但 #880 已把该 hand-off 从 `diagnosing-bugs` 里删除。上游 router 此处是滞后的；解读层按实际行为（无 hand-off）记录，并在此留痕。

## 对 `_digest/` 的影响

| 文件 | 影响程度 | 说明 |
|---|---|---|
| `system/invocation-model.md` | 🟡 | 新增"依赖如何表达"：Skill tool 措辞、一次一 skill、operative vs router、user-invoked carve-out |
| `system/design-philosophy.md` | 🟡 | "Dependency 表达"一节的引文已过时（`/skill`-style prose → Skill tool 调用）；顺带记录 em-dash 写作规则；另发现并修正一处误引（"wrangle determinism" 一句在 upstream 新旧版本中均不存在，替换为 writing-for-agents 第一段的原文） |
| `skills/engineering/diagnosing-bugs.md` | 🟡 | Phase 6 收缩为 Cleanup；设计意图/依赖关系/关键洞察里的 post-mortem hand-off 全部移除 |
| `skills/productivity/grilling.md` | 🟡 | 问题格式增加 `---` 分隔线 |
| `skills/productivity/wait-what.md` | 🟡 | 引用的正文加 CONTEXT-MAP 指引 |
| `skills/engineering/ask-matt.md` | 🟡 | "东西坏了"on-ramp 的 post-mortem hand-off 描述移除（注明上游 router 措辞滞后） |
| `skills/engineering/grill-with-docs.md` | 🟡 | 一行正文从 `/grilling session` 措辞改为 Skill tool 措辞 |
| `skills/productivity/grill-me.md` | 🟡 | 同上（thin-wrapper 例句更新） |
| `system/skill-anatomy.md` | 🟡 | frontmatter 一节补"description 含冒号必须加引号" |
| `skills/engineering/to-spec.md` | 🟢 | 引文 em-dash → 分号 |
| `skills/engineering/domain-modeling.md` | 🟢 | 引文 em-dash → 冒号 |
| `skills/engineering/improve-codebase-architecture.md` | 🟢 | "Scope before you scan — YAGNI" → "Scope before you scan: YAGNI" |
| `patterns/thin-wrapper.md` | 🟢 | wrapper 例句更新为 Skill tool 措辞 |
| `system/installation.md` | 🟢 | 安装故事本批未变（README/install-block 仅排版改写） |
| 其余 skills/patterns 文件 | 🟢 | 无逐字引用、无行为变更涉及的文件不需要动 |
| 新 in-progress skill（implement-spec/retro/pr） | — | 不覆盖（digest 只解读 promoted skill），毕业时再新增 |

## 对 `_faq_on_digest/` 的影响

| FAQ 条目 | 影响程度 | 说明 |
|---|---|---|
| 01 如何只安装部分 skill | 🟡 | `non-promoted.md` 中"link-skills 链接所有非 deprecated skill"已过时——现在也排除 `misc/` |
| 02 太多 skill 会过载吗 | 🟢 | promoted 集合未变 |
| 03 skill 需要特殊配置吗 | 🟢 | 结论不变 |
| 04 正确的安装方式 | 🟢 | 两条路径的故事未变 |
| 05 严肃工程师的完整安装 | 🟢 | 未变 |
| 06 如何更新全局与项目 skill | 🟢 | link-skills 的 symlink 行为（只建换不删）未变 |
| 07 工程技能迁移到办公场景 | 🟢 | 未变 |

## 对 `_handbook_*` 的影响

补记（2026-09-22，0005 合入后补做的手册层审计）。两本手册最后一次吸收上游是 v1.2.3（`7d5eb08` / `7ede178`，2026-08-08），本批 47 个上游提交到达时手册层未做同步。逐项核对结论：**两本手册的 tutorial 与 manual 正文均无需改动**。逐条留痕如下。

| 0005 变更条目 | 手册层涉及位置 | 结论 | 说明 |
|---|---|---|---|
| #878 Skill tool 调用措辞 | 手册以读者视角用 `/name` 斜杠命令指路；skill 间依赖只描述能力关系（如 grill-with-docs 调 grilling 与 domain-modeling） | 🟢 不改 | 措辞规范约束的是 SKILL.md 的 operative prose，不约束面向人的文档 |
| #880 user-invoked 不可达修复 | engineering manual/README、tutorial 00/01 一直写"由人运行一次 `/setup-matt-pocock-skills`" | 🟢 已对齐 | 手册的人称写法与 #880 修正后的语义一致，本批反而验证了手册的写法 |
| #880 diagnosing-bugs 删 post-mortem hand-off | verify.md / ship-run-evolve.md 的 diagnosing-bugs 单元均为方法论四段卡（先 red、失败回流四分类）；improve-codebase-architecture 的入口是 5.3"反复摩擦"，从未写成诊断收尾的 hand-off | 🟢 不改 | 手册从未引用被删除的机制 |
| #917 grilling 问题间 HR | 手册对 grilling 的描述停留在"逐轮访谈、复述并由人纠正"，无输出格式细节 | 🟢 不改 | 分隔线是输出排版，低于手册抽象层级 |
| #904 wait-what 按 CONTEXT-MAP 定位 | 多处写"用简易英语和项目共同术语 / CONTEXT.md 术语重新表达" | 🟢 不改 | 多 CONTEXT.md 仓库的定位机制是 skill 内部细节，不改变读者何时、为何使用 |
| #911 YAML 引号 | 无涉及 | 🟢 不改 | frontmatter 机制 |
| em-dash 清除及写作规则 | 手册为中文 prose，`——` 是既定中文标点风格 | 🟢 不改 | 本地下层文件不受此规则约束（见上文"基础设施/文档"表）；规则列名的文件类型也不含 `_handbook_*` |
| 三个新 in-progress skill（implement-spec / retro / pr） | 手册只覆盖 promoted 方法论；promoted 集合本批零变化 | 🟢 不改 | 毕业时再评估：implement-spec ↔ build.md 实现单元；retro ↔ ship-run-evolve 5.3 / 复盘；pr ↔ tutorial 09 与 code-review 材料 |
| #1025 link-skills 排除 misc | 手册安装章节指向仓库 README，不描述 link-skills 行为 | 🟢 不改 | 安装故事未变 |
| #891 grill-with-docs docs 页删节 | info-work 06 无"单写者"讨论 | 🟢 不改 | 手册未镜像 docs 页内容 |
| invocation.md "Dependencies between them" 成文 | 手册以能力关系描述依赖 | 🟢 不改 | 与手册写法一致 |

链接完整性：两本手册所有指向 `skills/**/SKILL.md` 与 ask-matt `PHASE-BOUNDARIES.md` 的相对链接逐一验证有效（promoted 集合未变，25 个不变）。

## 优先级建议

1. **第一优先**: `invocation-model.md`（新约定成文）+ `diagnosing-bugs.md`（行为变更）+ `grilling.md`（输出格式变更）——这三个是读者会直接感知的行为差异
2. **第二优先**: `design-philosophy.md`、`ask-matt.md`、`wait-what.md`、`grill-me.md`、`grill-with-docs.md`、`skill-anatomy.md`、FAQ 01
3. **可选**: 三个纯引文修正（to-spec、domain-modeling、improve-codebase-architecture）和 `thin-wrapper.md`

（本次同步中以上各项已全部完成；手册层审计为 0005 合入后补做，见"对 `_handbook_*` 的影响"一节。）
