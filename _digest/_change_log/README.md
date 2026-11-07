# Change Log / 上游同步记录

这个目录记录每次从上游 [mattpocock/skills](https://github.com/mattpocock/skills) 同步到本地的变更摘要。

## 与当前解读的边界

`_change_log/` 负责回答“从什么变成什么、为什么需要同步解读”；`_digest/system/`、`_digest/patterns/` 和 `_digest/skills/` 只描述当前行为与当前结构。

版本对比、旧行为、上游同步批次和“新增/升级/毕业”等时间性解释应写在这里。同步完成后，当前解读页要改写成不依赖历史背景也能成立的说明，避免新读者先理解已经失效的状态。

`_faq_on_digest/` 除了受上游变更影响的条目，也包含本地自增长的内容（例如 09–12 关于需求工程与验收的问答）。同步记录只覆盖被上游触及的条目，不要求每一条 FAQ 都能在日志里找到出处。

## 为什么需要这个

上游项目以 PR 流的形式持续演进——新的 skill 加入、现有 skill 重写、bucket 组织调整。这些变更会影响 `_digest/` 中的解读文章和 `_faq_on_digest/` 中的 FAQ 条目。没有一份同步记录，就无法知道哪些解读已经过时、哪些 FAQ 答案不再准确。

## 每条记录包含

- 同步窗口（日期范围 + 上游 PR 范围 + commit hash 跨度）
- 版本标签（发版点；没有 release 时写明“无 release”）
- 本地合入方式（fetch / merge 的具体步骤，以及冲突怎么解）
- 核心主题概括（这一批变更在做什么）
- 按文件域的变更拆解（具体哪些 skill / 基础设施变了）
- 对 `_digest/` 三个子目录的影响评估（🟢🟡🔴）
- 对 `_faq_on_digest/` 的影响评估
- 对 `_handbook_for_engineering/` 与 `_handbook_for_information_work/` 的影响评估（0005 起为固定条目；0004 的该节于 2026-09-22 补记）
- 优先级建议（先修什么、后修什么）

## 命名约定

```
NNNN-{descriptor}.md
```

- `NNNN`：递增序号，4 位补零（0001、0002、…）
- `{descriptor}`：简短的同步窗口描述（kebab-case），例如基线用 `baseline`，同步用日期范围或关键主题

补充文件（执行计划、审计）用下划线前缀，与主变更记录区分排序：
- `_plan-N-{描述}.md` — 分阶段更新本地文档的执行计划
- 只有同步影响面很大时才需要单独的执行计划文件；常规同步的影响分析直接内联在变更记录里

## 目录结构

```
_change_log/
├── README.md
├── _TEMPLATE.md              # 空模板，供后续同步复用
├── 0001-baseline.md          # 基线记录：首次记录时的上游状态
├── 0002-spec-tickets-wayfinder.md  # 规划管线重塑 + wayfinder 毕业 + 插件化发布
├── 0003-writing-for-agents-grilling-upgrade-skill-cleanup.md  # writing-for-agents 重构 + grilling 升级 + 集合收束
├── 0004-domain-modeling-trigger-context-adr.md  # domain-modeling 触发词调整（PR #848）
├── 0005-skill-tool-invocation-em-dash-sweep.md  # Skill tool 调用规范化 + em-dash 清除（PR #878~#1092）
├── 0006-graduate-implement-spec-pr-retro-glossary-rename.md  # 三 skill 毕业 + resolving-merge-conflicts 删除 + CONTEXT→GLOSSARY 改名（PR #876~#1160，v1.3.0/1.3.1）
├── 0007-managed-installs-scope-docs-unslop.md  # managed installs first + SCOPE 治理层 + docs unslop（PR #1168~#1341，v1.3.2）
└── 后续每次同步按编号递增
```

## 每次同步的流程

1. 配置 upstream remote（首次）: `git remote add upstream git@github.com:mattpocock/skills.git`（SSH；https 在部分网络不可达，见 0004）
2. 同步上游: `git checkout main && git fetch upstream --tags && git merge upstream/main`（`fetch main` 不带 annotated tag；要停在某个发版点就用 `git merge --ff-only vX.Y.Z^{}`）
3. 把新内容并入本地工作分支: `git checkout ethan && git merge main`
4. 研究上游 merge diff，按模板写新一条变更记录（编号递增）
5. 按影响表和优先级建议更新 `_digest/` 与 `_faq_on_digest/`
6. 审计两本手册（`_handbook_for_engineering/`、`_handbook_for_information_work/`）：逐项核对本批变更是否触及手册层，把结论写进本条记录的"对 `_handbook_*` 的影响"小节（0005 起的惯例；手册正文只在变更触及读者可感知的方法论时才改）
