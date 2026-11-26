# Sync NNNN: {descriptor}

> 复制本文件为新一条变更记录，替换所有占位符。编号递增。
>
> **前置条件：本批必须对应一个正式 tag。**没有新发版就没有这一条，写到版本标签时必须能填出一个具体的 `vX.Y.Z`。

**日期**: YYYY-MM-DD

**版本标签**: `vX.Y.Z`（release commit `{hash}`）。必填，填不出来说明不该写这条记录

**上游合并范围**: PR #{first-unsynced} ~ PR #{last-synced}

**提交跨度**: `{previous_tag}` → `{new_tag}`（`{start_hash_short}` → `{end_hash_short}`，共 N 个提交）

**本地合入**: {如何执行同步，如 "`git fetch upstream --tags` → `git merge --ff-only vX.Y.Z^{}` → `git merge main`"}（只合 tag，不合 `upstream/main`）

## 核心主题

{一段话概括这一批上游变更的性质。}

## 按文件域拆解

### skills/ — 具体 skill 变更

| Skill 文件 | PR | 变更 | 意义 |
|---|---|---|---|
| `{skill-name}` | #{NNN} | {改了什么} | {为什么对我们的解读重要} |

### 基础设施 / bucket 组织变更

| 维度 | PR | 变更 | 意义 |
|---|---|---|---|
| {area} | #{NNN} | {改了什么} | {为什么重要} |

## 对 `_digest/` 的影响

| 子目录 / 文件 | 影响程度 | 说明 |
|---|---|---|
| `system/{file}.md` | 🟢 / 🟡 / 🔴 | {具体影响} |
| `skills/{bucket}/{name}.md` | 🟢 / 🟡 / 🔴 | {具体影响} |
| `patterns/{name}.md` | 🟢 / 🟡 / 🔴 | {具体影响} |

## 对 `_faq_on_digest/` 的影响

| FAQ 条目 | 影响程度 | 说明 |
|---|---|---|
| `{NN}-{slug}/` | 🟢 / 🟡 / 🔴 | {需要复查什么} |

## 对 `_handbook_*` 的影响

| 变更条目 | 手册层涉及位置 | 结论 | 说明 |
|---|---|---|---|
| {变更} | `_handbook_for_engineering/` / `_handbook_for_information_work/` 的 {文件与单元} | 🔴 已改 / 🟡 待改 / 🟢 不涉及 | {为什么这样判断；不涉及时也要写明核对过哪里} |

## 优先级建议

1. **第一优先**: {先修的文件，简述原因}
2. **第二优先**: {其次要修的}
3. **可选**: {不紧急的}
