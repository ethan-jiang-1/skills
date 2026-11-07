# implement-spec

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/implement-spec/SKILL.md)

## 一句话

把**整份 spec + 它的 ticket graph** 一次性交给一支后台并发的 subagent 编队，全部实现到一个 integration branch 上——`implement` 的大规模并行版。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：一份 spec（且应有与之关联的 tickets）
- 前置配置 `setup-matt-pocock-skills`：tracker 未配置时，它会让你提示用户运行 `/setup-matt-pocock-skills`（收口环节受影响，但不会硬失败）

## 核心机制

前提条件写在最前面：

```
You have been provided a spec. This spec should have tickets associated
with it, describing how to implement the spec.

The issue tracker should have been provided to you. If not, tell the
user to run `/setup-matt-pocock-skills`.
```

两个关键认知先立住：

- **目标是一个 integration branch**——"The goal is the entire spec implemented on a single **integration branch**, with every ticket resolved the way the issue tracker closes work." 不是 PR。
- **tickets 是 task graph，不是步骤列表**——"They are a **task graph** with blocking relationships between them. This means there is always a **frontier** of tickets which are ready to be grabbed." 这正是 `to-tickets` 显式声明 blocking edges 的直接回报：永远有 ready 的 frontier 可以领取。

然后是九步流程：

1. **读 spec 和 tickets**，理解 task graph。
2. **（可选）exploration subagent**——处理 tickets 要求的探索（相关代码文件或外部文档）。关键是它能保存文件：markdown 笔记存在 **repo 外的一个共享目录**，让后续所有 subagent 都能读到。这样 implementer subagent 可以专注实现，不用自己做探索。
3. **创建 integration branch**。如果 tracker 通过 PR 收口工作、或用户要求 PR，则在第 5 步**首次 merge 之后**开一个 draft PR（原文的理由："a branch with no commits ahead of main can't open one"），并标记为 closing 该 spec 和 tickets。
4. **派 implementer subagent 实现 ticket**，每个在**自己的 worktree、自己的 branch** 上工作，尽量后台运行以获得最大并发。每个 implementer subagent 要做三件事：
   - 开始前**确认自己的 worktree 基于 integration branch**，不是就 reset 过去；
   - **调用 Skill tool 使用 `tdd`** 来构建这个 ticket；
   - 汇报完成之前，**先把 integration branch 的 tip merge 进自己的 branch**。
5. **merger subagent** 把完成的实现合回 integration branch。
6. **frontier 推进了就再派新的 implementer**——"If this changes the **frontier** of available tickets, kick off more **implementer subagents**... This allows for maximum concurrency."
7. **全部 ticket 完成后**，对 integration branch 调用 Skill tool 跑一次 `code-review`。审查发现的问题由**单个 implementer subagent** 修复。
8. **收口**：有 draft PR 就标记 ready for review；否则按 tracker 关闭工作的方式逐个 resolve ticket，并报告 integration branch。
9. **清理所有 implementer subagent 的 worktrees**。

每个 subagent（exploration、每个 implementer、merger）都以**全新的 context window** 启动，不是 fork 当前对话（2026-10 v1.3.2，#1341）。Codex 等 harness 默认 fork，会继承父上下文，正好抵消 subagent 的意义。

贯穿全程的沟通纪律：

```
Communication to and from subagents should be sparse. Communicate
primarily through **context pointers**: to the spec, tickets, research
notes, and previous commits. Don't duplicate information already
available via pointers.
```

## 设计意图

这个 skill 最有价值的读法是和 `implement` 对照：

| | `implement` | `implement-spec` |
|---|---|---|
| 编排单位 | 单个 ticket | 整份 spec 的 ticket graph |
| 并发 | 串行（一次一个） | 后台多 implementer 并发 |
| 落点 | commit 到当前 branch | integration branch |
| 收尾 | 每个 ticket 后 `/clear` | 全部完成后跑一次 `code-review` |

两者**编排粒度不同**，但共享同一条设计哲学："编排决定顺序，共享 skill 拥有规则"。`implement-spec` 自己也不定义怎么写代码——实现委托给 `tdd`，验收委托给 `code-review`，它只回答"谁在什么时候做哪个 ticket、结果落到哪里"。这是把 `implement` 的 single source of truth 又往前推了一层：规则只写一次，串行和并行两个编排器都能消费。

为什么目标是 integration branch 而不是 PR？SKILL.md 给出了硬性理由：**没有 commit 领先 main 的分支开不了 PR**。所以 PR 被降级为可选的后置动作——等首次 merge 进 integration branch 之后才开 draft PR。流程的目标被定义为"工作集成完毕"，而不是"文档流程闭环"，PR 只是 tracker 需要、或用户要求时的外化形式。

其他几个值得注意的设计选择：

- **探索和实现分离**——exploration subagent 把笔记存在 repo 外的共享目录，implementer 只消费不探索。职责切分让每个 subagent 的 context window 花在最该花的地方。
- **每个 implementer 先对齐 integration tip 再汇报**——这条约束把"报告完成"定义成"我的工作和最新集成状态兼容"。否则并发实现越多，收尾时的冲突雪球越大。
- **code-review 收尾、单个 implementer 修复**——并发写代码，**串行收尾**。最后一道审查放在集成之后，修复权不发散，避免多个人同时改出新的冲突。

## 依赖关系

- **依赖**：
  - `tdd`——implementer subagent 通过 Skill tool 调用它来构建每个 ticket
  - `code-review`——全部完成后对 integration branch 跑一次
  - `to-spec` / `to-tickets` 的**产物**——spec 和带 blocking edges 的 tickets 是输入
  - `setup-matt-pocock-skills`——tracker 未配置时无法收口工作
- **被依赖**：`ask-matt` 主流程把实现路由到这里，作为 `implement` 的**并行分支**——串行走 `implement`，整 spec 并行走 `implement-spec`
- **独立可用**：不适合。它消费上游产物，没有 spec 和 tickets 就没有 task graph 可编排

## 关键洞察

1. **frontier 是把 task graph 变成并发调度的钥匙**。`to-tickets` 花那么大力气让 blocking edges 成为 first-class 概念，在这里兑现了：只要依赖图存在，"下一步做什么"就不需要人工排期，frontier 天然给出所有可并行的工作单元。数据结构决定编排能力。
2. **共享 skill 是并发安全的前提**。多个 implementer 并发工作，如果"怎么写代码"各有一套说法，产出会不可比较。正因为规则收敛在 `tdd` 和 `code-review` 里，编排器才敢放心地复制工人。这印证了那条可迁移原则：**先统一规则，再增加并发**。
3. **"Communication to and from subagents should be sparse." 是 multi-agent 的 context 经济学**。不复制信息，只传指针（spec、tickets、笔记、commit），每个 subagent 按需加载自己的上下文。这和 `to-tickets` "ticket 不写具体文件路径" 是同一逻辑在 orchestration 层的延续——凡是能被指向的，就不要被转述。
