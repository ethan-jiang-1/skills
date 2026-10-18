# Sync 0004: domain-modeling 触发词调整（trigger on CONTEXT.md / ADR）

**日期**: 2026-08-15

**上游合并范围**: PR #789 ~ PR #848

**提交跨度**: `84fdeff` → `8b78b53`（5 个提交，1 个 PR merge，2 个文件，+6/−1）

**版本标签**: 无版本发布（仅 changeset patch，未 release）

**本地合入**: 修复 `upstream` remote 为 SSH（https 在此网络不可达，SSH 22/443 可通）→ `git fetch upstream main` → main 快进到 `8b78b53` → `git merge main` 并入 ethan（无冲突）。

## 核心主题

这是一次**极小的触发词（description）措辞调整**，不是行为变更。上游把 `domain-modeling` 的 model-invoked trigger 从「固定术语/ubiquitous language、记录架构决策、或被其他 skill 拉入」扩写成更直接的「讨论代码库术语、写或编辑 CONTEXT.md、记录或编辑 ADR」，并**删掉了 "another skill needs to maintain the domain model" 这一 caveat**——因为"由谁调用"应当由调用方显式声明，不该写进被调用技能的 description 里。行为（challenge/sharpen/写 ADR）完全没动。

## 按文件域拆解

### skills/engineering — 具体 skill 变更

| Skill 文件 | PR | 变更 | 意义 |
|---|---|---|---|
| `domain-modeling`（SKILL.md frontmatter description） | #848 | trigger 措辞：从 "pin down domain terminology / ubiquitous language, record an architectural decision, or when another skill needs to maintain the domain model" 改为 "discussing codebase terminology, writing or editing a CONTEXT.md, or recording or editing an ADR" | 触发场景更贴近实际动作（写 CONTEXT.md / ADR）；去掉"被其他 skill 拉入"的 caveat——调用责任归调用方 |
| `.changeset/domain-modeling-trigger-context-adr.md` | #848 | 新增 changeset（patch），记录触发词调整 | 首次显式记录该 description 层面的改动 |

### 基础设施 / bucket 组织变更

无（本次不涉及 bucket 组织、发布机制或文档工业化）。

## 对 `_digest/` 的影响

| 子目录 / 文件 | 影响程度 | 说明 |
|---|---|---|
| `skills/engineering/domain-modeling.md` | 🟡 | 「调用方式」trigger 措辞需对齐新描述；核心机制、设计意图、依赖关系均未变 |
| `system/design-philosophy.md` 等其余文件 | 🟢 | 行为未变，仅触发词；无其它需改 |

## 对 `_faq_on_digest/` 的影响

| FAQ 条目 | 影响程度 | 说明 |
|---|---|---|
| 全部条目 | 🟢 | 仅提及 domain-modeling 存在，不涉及触发词细节；无需改动 |

## 对 `_handbook_*` 的影响

补记（2026-09-22）：两本手册当时停在 v1.2.3（`7d5eb08`，2026-08-08），未含本批 #848。唯一变更（domain-modeling 触发词）不触及手册层：两本手册从未引用旧触发词（"被其他 skill 拉入 / another skill needs to maintain the domain model"一类措辞零命中），对 domain-modeling 的描述停留在方法论层（写 CONTEXT.md / ADR / glossary）。🟢 正文无需改动。

## 优先级建议

1. **第一优先**: `_digest/skills/engineering/domain-modeling.md` 的「调用方式」trigger 措辞对齐（本次已改）
2. **第二优先**: 无
3. **可选**: 无——本次改动面极小，不涉及安装、路由（ask-matt 中 domain-modeling 描述仍准确）、文档页或 FAQ。
