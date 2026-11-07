# implement

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/implement/SKILL.md)

## 一句话

主流程的**实现终点**——拿到一个 spec + ticket，用 TDD 构建，用 code-review 验证，然后 commit（其后还有 `/pr` 塑形 PR、`/retro` 复盘收尾）。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：要实现的 spec 或 tickets（在 prompt 中指明）

## 核心机制

整个 `SKILL.md` 的 body 极短，就是这几条指令：

```
Implement the work described by the user in the spec or tickets.
If the user passes a ticket reference, fetch it from the issue tracker
and state its title before starting. If the reference is ambiguous, ask.
Call the Skill tool with "tdd" where possible, at pre-agreed seams.
Run typechecking regularly, single test files regularly,
and the full test suite once at the end.
Once done, call the Skill tool with "code-review" to review the work.
Commit your work to the current branch.
```

这是一个**编排器（orchestrator）**——它自己不定义怎么做，而是组织子 skill 的执行顺序：
0. 解析传入的 ticket 引用：先 fetch，再报出标题；引用有歧义就问（2026-10 #1196 新增）
1. `/tdd` → red-green 循环，一次一个切片（经 Skill tool 调用）
2. 持续 typecheck + 单文件测试（经常跑）
3. 结束时**跑一次完整测试套件**（全量只在最后）
4. `/code-review` → Standards + Spec 两轴审查（经 Skill tool 调用）
5. commit

## 设计意图

在 `ask-matt` 的主流程中，`implement` 是实现阶段的串行路径。它假设前面的 `grill-with-docs` → `to-spec` → `to-tickets` 已经把问题分解为 agent-ready 的独立 ticket，`implement` 只负责执行一个 ticket；想整份 spec 一口气并行实现时，改走它的并行替代 `/implement-spec`。

关键设计选择：
- **不定义"怎么实现"**——委托给 `tdd` 和 `code-review`。`implement` 的职责是编排，不是执行。
- **pre-agreed seams**——测试的缝（seam）应该在 spec 或 earlier discussion 中已经约定好了。`implement` 不做新的设计决策。
- **结束时 commit**——这是明确的一步。不是为了"保存进度"，而是标志着这个 ticket 的工作完成。

## 依赖关系

- **依赖**：`tdd`、`code-review`（编排这些 skill）
- **被依赖**：主流程的终点
- **独立可用**：需要 `tdd` 和 `code-review` 一起安装

## 关键洞察

1. **`implement` 的简洁是它最大的优点**。它不重复 `tdd` 或 `code-review` 的内容——它只定义"先做什么、再做什么、什么时候算完"。这是 single source of truth 的实践。
2. **它是串行路径中唯一会修改代码的步骤**。前面的 `grill-with-docs`、`to-spec`、`to-tickets` 都在产出文档和 ticket——`implement` 是写代码的那个（并行路径里，`implement-spec` 的 implementer subagent 同样写代码，但每个仍内嵌 `/tdd` 纪律）。
3. **结束时的提交不是可有可无的**（源码只有一句 `Commit your work to the current branch.`）。它关闭了这个 ticket 的工作循环；把 spec 和 ticket 的引用写进 commit message，后续的考古者才能追溯到原始需求——这是解读给出的实践建议，源码并未强制。
