# Sync 0002: 规划管线重塑（spec/tickets）+ wayfinder 毕业 + 插件化发布

**日期**: 2026-07-31

**上游合并范围**: PR #455 ~ PR #681

**提交跨度**: `272f99b` → `2ab9580`（84 个提交，123 个文件，+1244/−531）

**版本标签**: v1.1.0（落在本次区间内）；v1.0.0、v1.0.1 早于区间起点（本次区间内上游开始用 changeset 正式发版）

**本地合入**: 新增 upstream remote → `git fetch upstream` → main 快进到 `2ab9580` → `git merge main` 并入 ethan（无冲突）。

## 核心主题

这一批上游变更的实质是**把"想法→工作"的管线从头梳理了一遍**：规划技能族改名换姓（PRD→spec、issues→tickets），wayfinder 从 in-progress 毕业进入 engineering，prototype 从"用完即删"改成"归档为 primary source"，setup 技能大幅瘦身，同时整个仓库升级成了原生 Claude Code 插件 + marketplace，并给每个 skill 加了 Codex 元数据（`agents/openai.yaml`）。这是体系的一次"正名 + 封装"——概念统一、术语统一、分发方式统一。

## 按文件域拆解

### skills/engineering — 规划管线重塑（最大主题）

| 维度 | PR | 变更 | 意义 |
|---|---|---|---|
| `to-prd` → `to-spec` | #464 | 重命名，正文最小改动，保留 "(you may know this document as a PRD)" 桥接句（该句后来在 a2f9333 删除，落在 0003 窗口） | 术语从 PRD 统一为 spec |
| `to-issues` → `to-tickets` | #464 #469 | 重命名 + 重构：tracer-bullet ticket 显式声明 blocking edges；新增本地文件 tracker（`.scratch/<feature>/issues/`）；wide refactor 走 expand-contract 模式（#469）；每个切片限制在一个 fresh context window；提出 "frontier"（所有 blocker 完成的可领取 ticket）概念 | 从"拆 issues"升级为"拆带依赖图的纵向切片" |
| `wayfinder` in-progress → engineering | #455 #456 #459 #460 #461 #462 #472 #534 #538 #464 | 重写（20+ commit）：goal→destination、investigation ticket→decision ticket、Fog→Not yet specified、新增 HITL/AFK 分类、"Plan don't do"、map body 增加 Destination / Out of scope、chart 时两次 grilling（先定 destination 再 breadth-first 画 frontier）、no-fog early exit、chart 时 fire research subagents；#464 完成毕业 | 规划大型/迷雾工作流的正式框架 |
| `ask-matt` 路由更新 | #464 #535 | PRD/issue → spec/ticket；新增 `/wayfinder` on-ramp（"foggy greenfield effort"），与 `/grill-with-docs` 对照；wayfinder 只产 decisions 不构建，map 清晰后交回 `/to-spec` | 路由图随管线重塑 |
| `improve-codebase-architecture` | #533 | Explore 阶段新增 "Scope before you scan — YAGNI"（按 commit 热区决定看哪里）；"design tree"→"decision tree" | 扫描前先圈定范围 |

### skills/engineering — 行为/哲学变化

| 维度 | PR | 变更 | 意义 |
|---|---|---|---|
| `prototype`（SKILL/LOGIC/UI） | #488 | Rule 6 "Delete or absorb" → "Capture it when done"：验证后的决策并入 main，原型本体（含落选变体、switcher、TUI shell）提交到 throwaway branch 作为 primary source，在实现 issue 上留 context 指针 | 反转"用完即删"，原型成为决策审计线索 |
| `implement` | — | description 中 PRD/issues → spec/tickets | 纯术语对齐 |
| `setup-matt-pocock-skills` | #502 #681 | 大幅重写：每节先给推荐答案；`triage` 未装则整节跳过；Section C 默认 single-context（monorepo 信号才问多上下文）；PRs-as-request-surface 不再提问、模板里默认 off | 安装流程大幅简化 |

### skills/productivity

| 维度 | PR | 变更 | 意义 |
|---|---|---|---|
| `grilling` | #532 | 适用范围从 plan 扩展到 plan/decision/idea；fact/decision 显式分离（fact 自行查环境，每个 decision 单独问用户） | 从"拷问计划"泛化为"拷问任何决定" |
| `writing-great-skills` | #463 | 新增 **Negation** 失败模式 + GLOSSARY 条目：靠禁止措辞会把违禁概念拉进上下文变得更可用（粉红大象效应），应正向描述目标行为 | skill 作者新反模式 |
| `handoff` | — | PRDs → specs 术语对齐 | 纯术语 |

### 基础设施 / 发布 / 组织

| 维度 | PR | 变更 | 意义 |
|---|---|---|---|
| Claude Code 插件 | #536 | 新增 `.claude-plugin/plugin.json`（v1.2.0，skills 数组 = 22 个 promoted skill）和 `marketplace.json`（自托管 marketplace）；ADR 记录为何暂不做 Codex 插件 | 仓库成为原生 Claude Code 插件 |
| Codex 元数据 | #551 | 每个 skill 新增 `agents/openai.yaml`（display_name、short_description；user-invoked 加 `policy.allow_implicit_invocation: false`） | 双 harness 分发 |
| 版本发布 | #353 #464 | changeset 发布 v1.1.0；新增 CHANGELOG.md；tags v1.0.0/v1.0.1/v1.1.0；package.json → 1.1.0 | 首次正式版本化 |
| README 安装拆分 | #681 | 安装路径按受众分三条：Claude Code 插件（`claude plugins install mattpocock-skills`）、Codex/其他 agent（`npx skills add`）、tinkerer（同样命令但强调可编辑可 fork）；明确"两种哲学：订阅 vs fork" | 安装心智模型重构 |
| `AGENTS.md` | — | 变为指向 CLAUDE.md 的 symlink | 一套文档双 agent 使用 |
| `CLAUDE.md` / `CONTEXT.md` | — | invocation 模型加入 openai.yaml policy；CONTEXT 术语 issue→ticket、新增 Decision ticket 词条 | 项目约定同步 |
| code-review、resolving-merge-conflicts 补齐 promoted 接线 | #539 | 二者目录基线时已在 `skills/engineering/`，此 PR 补齐了 README / plugin.json 里的 promoted 引用（finish-promoted-wiring） | promoted 集合正式化 |
| 新 in-progress skill | #505 #572 #586 | `setup-ts-deep-modules`、`to-questionnaire`、`batch-grill-me` 进入 in-progress（未 promoted，不影响解读但值得留意） | 孵化中 |

## 对 `_digest/` 的影响

| 文件 | 影响程度 | 说明 |
|---|---|---|
| `skills/engineering/to-issues.md` | 🔴 | 改名 `to-tickets.md` + 重写：blocking edges、本地 tracker、expand-contract、frontier |
| `skills/engineering/to-prd.md` | 🔴 | 改名 `to-spec.md`：PRD → spec 术语 |
| `skills/engineering/wayfinder.md` | 🔴 | **新增**解读（wayfinder 毕业进 engineering） |
| `skills/engineering/ask-matt.md` | 🔴 | 路由图更新：spec/ticket 术语、新 `/wayfinder` on-ramp |
| `skills/engineering/prototype.md` | 🟡 | 保留模型反转：删→归档为 primary source |
| `skills/engineering/setup-matt-pocock-skills.md` | 🟡 | 流程重写：推荐前置、条件跳节 |
| `skills/productivity/grilling.md` | 🟡 | 泛化 + fact/decision 分离 |
| `skills/productivity/writing-great-skills.md` | 🟡 | 新增 Negation 失败模式 |
| `system/invocation-model.md` | 🟡 | 新增 Codex 层（openai.yaml policy） |
| `system/installation.md` | 🔴 | 安装心智模型重构：插件订阅 vs npx fork |
| `system/design-philosophy.md` | 🟢 | 术语对齐（spec/ticket）；prototype 归档哲学若被提及则需更新 |
| `system/skill-anatomy.md` | 🟢 | `agents/openai.yaml` 成为 skill 组成部分 |
| `skills/engineering/implement.md` | 🟢 | 术语对齐 |
| `skills/engineering/improve-codebase-architecture.md` | 🟢 | YAGNI 范围先行 + decision tree 措辞 |
| `skills/productivity/handoff.md` | 🟢 | 术语对齐 |

## 对 `_faq_on_digest/` 的影响

| FAQ 条目 | 影响程度 | 说明 |
|---|---|---|
| 04 正确的安装方式 | 🔴 | 安装故事已拆三条路径（插件/npx/tinkerer），旧答案过时 |
| 01 如何只安装部分 skill | 🟡 | 插件整包安装 vs npx 可选——部分安装只在 npx 路径成立 |
| 05 严肃工程师的完整安装 | 🟡 | 插件 marketplace + 版本更新机制（plugin version 决定更新） |
| 02 太多 skill 会过载吗 | 🟢 | 结论仍成立（promoted 22 个，ask-matt 路由不变） |
| 03 skill 需要特殊配置吗 | 🟢 | 结论仍成立；可补一句 openai.yaml 元数据 |

## 优先级建议

1. **第一优先**: 重命名并更新 `to-issues.md`→`to-tickets.md`、`to-prd.md`→`to-spec.md`；新增 `wayfinder.md`；更新 `system/installation.md` 和 FAQ 04——这三块是用户直接可感知的变化
2. **第二优先**: 更新 `ask-matt.md` 路由、`prototype.md` 保留模型、`grilling.md`、`writing-great-skills.md`、`system/invocation-model.md`
3. **可选**: 纯术语对齐的 `implement.md`、`handoff.md`、`improve-codebase-architecture.md`、`system/skill-anatomy.md`；FAQ 01/05 补注
