# Sync 0001: Baseline — 初始同步状态

**日期**: 2026-07-31

**上游状态**: 已同步至 PR #436（2026-07-03 合并）

**提交位置**: `272f99b`（merge: wayfinder-assign-to-claim）

**本地合入**: 初始 fork——此基线之前的全部上游历史通过 git clone/fork 直接带入，`main` 分支即当前上游快照，`ethan` 分支在其上叠加个人解读层。

## 核心主题

这条基线是在上游经历了一系列快速迭代后建立的。截至 PR #436，项目已经从早期的简单 skill 集合演变为一个有组织的体系：engineering 和 productivity 两个 promoted bucket、ask-matt 作为路由中心、wayfinder 作为规划工作流、以及一套完整的 skill 设计哲学（writing-great-skills / grilling 等）。个人的 `_digest/` 解读和 `_faq_on_digest/` FAQ 均基于此基线撰写。

## 当前解读覆盖范围

### `_digest/system/`（4 个文件）

- `design-philosophy.md`
- `installation.md`
- `invocation-model.md`
- `skill-anatomy.md`

### `_digest/skills/engineering/`（16 个文件）

ask-matt、code-review、codebase-design、diagnosing-bugs、domain-modeling、grill-with-docs、implement、improve-codebase-architecture、prototype、research、resolving-merge-conflicts、setup-matt-pocock-skills、tdd、to-issues、to-prd、triage

### `_digest/skills/productivity/`（5 个文件）

grill-me、grilling、handoff、teach、writing-great-skills

### `_digest/patterns/`（2 个文件）

- `disclosed-reference.md`
- `thin-wrapper.md`

### `_faq_on_digest/`（5 条）

01 如何只安装部分 skill、02 太多 skill 会过载吗、03 skill 需要特殊配置吗、04 正确的安装方式、05 严肃工程师的完整安装

## 覆盖情况

基线时 **promoted bucket（engineering 16 + productivity 5 = 21）全部有 digest 覆盖**，无缺口。非 promoted bucket（in-progress / misc / personal / deprecated）**有意不覆盖**——digest 只解读 promoted skill。其中 in-progress 的 `wayfinder` 在后续同步中毕业进入 engineering，需要新增解读（见 0002）。

## 对 `_digest/` 的影响

| 子目录 | 影响程度 | 说明 |
|---|---|---|
| `system/`（4 文件） | 🟢 基线 | 已覆盖当前系统机制 |
| `skills/engineering/`（16 文件） | 🟢 基线 | 已覆盖基线全部 16 个 engineering skill；唯一缺口是 in-progress 的 wayfinder 毕业后需新增解读（见 0002） |
| `skills/productivity/`（5 文件） | 🟢 基线 | 已覆盖当前 productivity skill |
| `patterns/`（2 文件） | 🟢 基线 | 已覆盖 thin-wrapper 和 disclosed-reference |

## 对 `_faq_on_digest/` 的影响

| FAQ 条目 | 影响程度 | 说明 |
|---|---|---|
| 01–05 | 🟢 基线 | 均基于当前 skill 集合、invocation model 和 CLI 行为撰写 |

## 后续同步准备

1. 配置 upstream remote: `git remote add upstream https://github.com/mattpocock/skills.git`
2. 同步流程: `git checkout main && git fetch upstream && git merge upstream/main`
3. 将新内容并入 ethan: `git checkout ethan && git merge main`
4. 检查冲突（尤其是 `_digest/` 与 `_faq_on_digest/` 的本地内容）
5. 按模板创建下一条变更记录（0002）
