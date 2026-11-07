# code-review

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/code-review/SKILL.md)

## 一句话

**双轴审查**——Standards（代码符合规范吗？）+ Spec（代码实现了需求吗？）——两个轴作为**并行 sub-agent** 运行，结果并排报告，不合并、不重新排序。

## 调用方式

- **model-invoked**（无 `disable-model-invocation`，trigger：review a branch、PR、changes since a fixed point）
- 参数：可选（fixed point：commit SHA、branch、tag、`main`、`HEAD~5`）

## 核心机制

五步流程：

1. **Pin the fixed point** — 确定比较基准，用 three-dot diff（`git diff <fixed>...HEAD`）。**先 fail-fast 验证**：确认 fixed point 能解析（`git rev-parse`）且 diff 非空——坏 ref 或空 diff 应该在这里失败，而不是在两个并行 sub-agent 里浪费跑一轮
2. **Identify the spec source** — 从 commit message 中的 issue 引用、用户参数、或 `docs/`/`specs/`/`.scratch/` 中找到 spec
3. **Identify the standards sources** — **搜索**仓库里所有记录“代码该怎么写”的文件；`CODING_STANDARDS.md` / `CONTRIBUTING.md` 存在时必须进清单。再加上内置的 12 种 Fowler 代码坏味 baseline
4. **Spawn both sub-agents in parallel** — Standards agent 和 Spec agent 同批发出、**在前台**跑，父流程消费两份返回的报告（并行不等于后台）
5. **Aggregate** — 两个报告并排展示，不合并、不重新排序

**Standards 轴的内置 baseline**（12 种 Fowler 坏味）：Mysterious Name、Duplicated Code、Feature Envy、Data Clumps、Primitive Obsession、Repeated Switches、Shotgun Surgery、Divergent Change、Speculative Generality、Message Chains、Middle Man、Refused Bequest。每个坏味有"是什么 → 怎么修"的简短说明。

两个关键规则：
- **Repo 标准覆盖 baseline**：如果 repo 的标准明确允许 baseline 会 flag 的东西，压制坏味警告。
- **永远是判断，不是违规**：每个坏味是 "labelled heuristic"，不是硬违规。

2026-10（v1.3.2，#1208）把“标准来源”从认两个文件名改成扫描仓库：任何记录写作规范的文件都算，两个知名文件只是保底必进项。同时 sub-agent 从后台改为前台并行，tracker 文档也不再写死 `docs/agents/issue-tracker.md` 这个路径。

## 设计意图

双轴分离是这个 skill 最核心的洞察：

> "A change can pass one axis and fail the other:"
>
> "Reporting them separately stops one axis from masking the other."

如果合并报告，代码质量的 nitpick 很容易淹没 spec 正确性的问题（或者反过来）。分开报告意味着两条信息都不会被另一条掩盖。

Fowler 坏味 baseline 确保即使 repo 没有任何 coding standard 文档，review 也仍然有牙齿——但同时 repo 的标准可以覆盖 baseline。这是一个务实的"有默认但可覆盖"的设计。

## 依赖关系

- **依赖**：`setup-matt-pocock-skills`（前置配置——需要它产出的 tracker 文档来 fetch issue；文档路径由 setup 提供，不再硬编码；未配置时它会让你先去跑一次 setup，不会硬失败）
- **被依赖**：`implement` 与 `implement-spec` 内部调用它
- **独立可用**：需要先跑 setup（或手动提供 issue tracker 信息）。如果没 spec，Spec 轴跳过。

## 关键洞察

1. **"不合并两个轴的结果"是结构性的诚实**。这不是偷懒——合并会让一个轴的问题类型主导另一个。代码质量和需求正确性是正交的，保持它们分开是正确的建模。
2. **12 种 Fowler 坏味 baseline 是一个聪明的可移植性设计**。在没有任何标准的 repo 里，review 仍然有内容。在有详细标准的 repo 里，标准覆盖 baseline。两种情况下 review 都能工作。
3. **Three-dot diff（`...`）的使用是精确的**——和 merge-base 比较，不是和 fixed point 本身比较。这意味着如果 fixed point 是 `main`，它比较的是从 `main` 分叉之后的改动，不包括 `main` 上新增的东西。
