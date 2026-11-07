# Subagent Orchestration 模式

## 结论

Matt 的 skill 确实会显式使用 subagent，但不是把它当成泛用的“多开几个 agent”。现行模式把子代理限定为五种不同的工作：**正交判断**、**后台事实收集**、**有意分歧的设计探索**、**范围受控的代码库侦察**，以及**实现期的 fan-out**（wayfinder 的协调 worker 归入后台事实收集；实现期 fan-out 只在下表与正文 §3 出现）。父 skill 保留前提检查、用户沟通和最终判断；worker 只完成一块输入与输出都封闭的 legwork。

2026-10（v1.3.2，#1341）之后，这条边界有了一条统一写法：**每个 dispatch 都要求以全新的 context window 启动，而不是 fork 当前对话**。八个 skill（`implement-spec`、`code-review`、`codebase-design`、`improve-codebase-architecture`、`wayfinder`、`research`、`grilling`、`chief-of-staff`）都写上了这句。理由不是洁癖：部分 harness（Codex 是明确的一例）默认 fork 父对话，fork 会继承父上下文，恰好抵消了 subagent 存在的意义。CLAUDE.md 也把这条列为仓库规则。

![父 agent 与不同 worker 模式的关系](./figures/subagent-orchestration.svg)

在当前 promoted buckets（`engineering/`、`productivity/`）中，直接或条件性地调度 worker 的一手材料是：

| Source | 调度方式 | 父流程如何收敛结果 |
|---|---|---|
| [`skills/engineering/code-review/SKILL.md`](../../skills/engineering/code-review/SKILL.md) | 两个平行 review subagent | 按 `Standards` / `Spec` 分栏，禁止混合或重排 |
| [`skills/engineering/research/SKILL.md`](../../skills/engineering/research/SKILL.md) | 一个后台 research agent | 一份带 citation 的 Markdown artifact |
| [`skills/engineering/wayfinder/SKILL.md`](../../skills/engineering/wayfinder/SKILL.md) | 每个 research ticket 一个 `/research` worker，可并行 | ticket、`research/<name>` 分支和 context pointer |
| [`skills/engineering/improve-codebase-architecture/SKILL.md`](../../skills/engineering/improve-codebase-architecture/SKILL.md) | 一个通用 sub-agent 探索代码库 | 由父流程产出候选并让用户选择 |
| [`skills/engineering/codebase-design/DESIGN-IT-TWICE.md`](../../skills/engineering/codebase-design/DESIGN-IT-TWICE.md) | 3+ 平行设计 worker | 顺序展示、按固定维度比较、父 agent 给推荐 |
| [`skills/engineering/implement-spec/SKILL.md`](../../skills/engineering/implement-spec/SKILL.md) | 每个 ticket 一个 implementer subagent，各自独立 worktree 后台并发；merge 交给 merger subagent | 按 task graph 推进 frontier，最终在 integration branch 上跑一次 `code-review` |

`DESIGN-IT-TWICE.md` 一行的调度细节不在主 `SKILL.md`：[`codebase-design/SKILL.md`](../../skills/engineering/codebase-design/SKILL.md) 第 114 行用条件明确的 context pointer 把“Exploring alternative interfaces”导向 `DESIGN-IT-TWICE.md`。这本身就是组织手法，而不是遗漏。

## 1. 平行的正交审查：Fork-Join

[`code-review/SKILL.md`](../../skills/engineering/code-review/SKILL.md) 第 11 行说两个轴并行是为了让它们“don't pollute each other's context”；第 58--80 行给出了完整的 fork-join 协议：

1. 父 agent 先固定 three-dot diff，并验证 ref 可解析且 diff 非空（第 17--23 行）。这是共享前提的 fail-fast，不让两个 worker 各自白跑一轮。
2. 两个并行 subagent 调用（第 58 行，"Spawn both sub-agents in parallel"）：一个只查 Standards，一个只查 Spec。
3. 每个 worker 都得到封闭的 brief：共同的 diff/commit list，加上该轴专属的 source 和不超过 400 字的 report schema。第 63 行特别说明 smell baseline 必须全文塞进 prompt，因为“the sub-agent has no other access to it”。
4. 没有 spec 时不硬凑并行：跳过 Spec worker，并在最终报告中说明（第 72 行）。
5. 父 agent 只做轻度清理并分栏呈现；“Do **not** merge or rerank findings”（第 76 行）。

**何时适用：** 两个判断都读同一个对象，但彼此没有输出依赖，而且混成一个 prompt 会相互抢注意力，例如规范符合性和需求符合性。

**权衡与 guardrail：** 并行会重复传入上下文，也会放大错误的共同假设。因此先 pin 输入、让每个 worker 引用自己的证据、限制输出格式。这里的“汇总”不是投票或折叠成一个分数；保留两个轴，才不会让代码风格问题掩盖需求错误，反之亦然。

2026-10（#1208）把这条协议收紧了一步：两个 sub-agent 调用**同批发出、在前台运行**，父流程消费它们返回的报告。并行修饰的是彼此独立，不是“扔到后台不管”——后台化只适合 `research` 那种父流程可以继续做别的事的叶子任务。

## 2. 后台叶子任务：把事实沉淀为 artifact

[`research/SKILL.md`](../../skills/engineering/research/SKILL.md) 只有 12 行，但边界非常清楚：

> “Spin up a **background agent** to do the research, so you keep working while it reads.”

它给 worker 的完成契约也只有三件事（第 10--12 行）：只查 primary sources；让每个声明回到拥有它的来源；写出一份逐条 citation 的 Markdown，并遵循当前仓库的笔记位置约定。

**何时适用：** 要等外部文档、源码、规范或第一方 API 的事实，且主会话可以继续推进其他不依赖该事实的工作。

**权衡与 guardrail：** 这不是“让另一个 agent 直接回答问题”。可复用的产物是文件，而不是一段易丢的聊天返回；citation 和 primary-source 限制则把质量门槛写进 worker contract。涉及用户偏好、价值判断或尚未授权的决定时，不能把问题伪装成 research 后交给后台 agent。

`research` 也因此适合作为一个可复用的 model-invoked leaf，而不是把检索协议复制进每个 orchestration skill。

## 3. 协调器与 worker 的持久化交接：Wayfinder

[`wayfinder/SKILL.md`](../../skills/engineering/wayfinder/SKILL.md) 把长任务建模成 issue tracker 上的 map 和 decision tickets，而不是父 agent 内存中的待办列表：

- 第 75--80 行先把 ticket 分成 HITL 和 AFK。只有需要仓库外知识的 `research` ticket 由 `/research` subagent 完成；需要人的决定仍是 HITL，agent 不能代答。
- 第 67 行要求先 assign 才开始做，assignee 就是并发 claim，避免两个 session 重复拿同一 ticket。
- 第 105、115 行规定通常一次 session 只处理一个 ticket，但 research 是例外：建图后，为每个 research ticket 平行启动 `/research` worker。
- worker 的发现放在一次性的 `research/<name>` 分支，并从 ticket 建 context pointer（第 115 行）；第 125--126 行再把 resolution 回写为评论、关闭 ticket、更新 map。
- 第 128 行直接承认并发 session 会同时编辑 tracker，协调状态因此必须外置、可见、可抢占。

**何时适用：** 工作超过一个 context window、存在显式依赖关系、又有一部分独立事实可以异步收集时。

**权衡与 guardrail：** tracker、claim、分支和 pointer 都增加仪式感，小任务不值得承担。它们解决的不是“派不派 agent”，而是多会话下的 ownership、依赖和结果可发现性。把结果只留在 parent chat，或让 research worker 顺手做决定，都会破坏这个模型。

## 4. 有意制造差异的并行设计：Divergent Fan-Out

[`DESIGN-IT-TWICE.md`](../../skills/engineering/codebase-design/DESIGN-IT-TWICE.md) 的目标不是更快地产出同一个答案，而是反制“第一想法就是最好”的偏见：

1. 第 9--17 行先把约束、依赖和示意代码讲给用户；用户阅读和思考时，worker 开始并行工作。
2. 第 21 行要求 3+ 并行 subagent，第 23 行再给每人**独立 technical brief**，并分配互相拉开的约束：最小接口、最大弹性、常见调用者优先，必要时 ports-and-adapters。
3. 所有 worker 都注入 `SKILL.md` 的架构词汇和 `GLOSSARY.md` 的领域词汇（第 30 行），但输出必须是相同的五段 schema：interface、usage、seam 后隐藏的实现、依赖策略、trade-off（第 32--38 行）。
4. 父 agent 不把候选直接多数表决：第 40--44 行要求顺序展示，按 depth、locality、seam placement 用 prose 比较，随后给有判断的推荐，必要时提出 hybrid。

**何时适用：** 模块接口有多种真实可行形状，错误的早期收敛代价很高，且可以用稳定评价维度比较候选时。

**权衡与 guardrail：** 多个 worker 很容易生成同质答案，因此 prompt 必须显式制造张力，而不是只说“给我三个方案”。统一 vocabulary 和输出 schema 让候选可比较；不同约束让它们真的不同；最终 recommendation 仍属于了解问题全貌的 parent，而不是交给 worker 投票。

这是一个很好的 **progressive disclosure** 例子。`codebase-design` 的主文件通常只是共享 vocabulary；只有进入“alternative interfaces”分支才加载并行调度细节。[`writing-for-agents/SKILL.md`](../../skills/productivity/writing-for-agents/SKILL.md) 第 32--44 行正好说明：只在某些 branch 需要的 reference 应放到带触发条件的 context pointer 后面，主文件才不会因少用分支而膨胀。

## 5. 单个侦察 worker：先收窄，再委派

[`improve-codebase-architecture/SKILL.md`](../../skills/engineering/improve-codebase-architecture/SKILL.md) 第 20--35 行不是并行 fan-out，而是更轻的 Explore delegation：父 agent 先接受用户指向，或用 git history 找 hot spots，先读 `GLOSSARY.md` 和相关 ADR；随后才派一个探索 subagent 走代码库。worker 不是漫游式“找所有问题”，而是按 shallow module、泄漏的 seam、缺乏 locality、难测区域和 deletion test 这些 lens 调查。

**何时适用：** 父 agent 需要一轮较广的代码库勘察，但还不该做接口决策时。

**权衡与 guardrail：** 开放式 Explore 很容易产出泛泛建议，所以 scope 在 spawn 前收紧，结果之后也要交给用户选 candidate（第 60 行）。只有用户选择 candidate 后，才在第 71 行条件性进入前一节的 design-it-twice fan-out。

## 6. Agent Brief 是交接产物，不是 subagent spawn

“agent”一词出现不代表当前 skill 启动了子代理。Matt 把**为未来 agent 准备工作**和**现在派一个 worker**分得很清楚：

| Source | 实际做什么 | 为什么不算直接 subagent orchestration |
|---|---|---|
| [`triage/SKILL.md`](../../skills/engineering/triage/SKILL.md) | 将 issue 移到 `ready-for-agent` 时附上 agent brief（第 35、74--80 行） | 写的是可被未来 AFK agent 领取的契约，没有 Agent tool call |
| [`triage/AGENT-BRIEF.md`](../../skills/engineering/triage/AGENT-BRIEF.md) | 规定 brief 是 AFK agent 的 authoritative specification（第 1--5 行） | 这是 durable handoff 格式：行为契约、可测试 acceptance criteria、out-of-scope；不是调度指令 |
| [`to-tickets/SKILL.md`](../../skills/engineering/to-tickets/SKILL.md) | 生成带 blocking edges 的 `ready-for-agent` tracer-bullet tickets（第 58--65 行） | 它建立可并发领取的工作图，但不在本次运行中创建 worker |
| [`handoff/SKILL.md`](../../skills/productivity/handoff/SKILL.md) | 把当前对话保存为临时目录的 handoff document（第 8--16 行） | 新 session 由人另行打开；skill 本身只制作输入 artifact |
| [`ask-matt/SKILL.md`](../../skills/engineering/ask-matt/SKILL.md) | 说明 `/research` 会委托 background agent（第 86 行） | router 只路由，不执行 spawn |

这个边界很重要：**agent-ready 是消息格式和队列状态；subagent orchestration 是当前流程真的发起一个独立 worker。** 前者强调时间上的耐久性，因而避免路径和行号、写清行为与验收标准；后者强调本次调用的输入封闭、调度和收敛规则。

## 从这些 skill 学到的写法

1. **先按依赖关系决定要不要并行。** 正交判断可以 fork-join；外部事实可后台化；需要人作答的分支保持 HITL；有顺序依赖的步骤不要为了“更多 agent”硬拆。
2. **父 skill 持有控制面，worker 持有数据面。** 父方负责 scope、前提验证、权限边界、比较和面对用户的决定；worker 只拿一个完整 brief，交一个受限产物。
3. **把 worker 当作没有隐式上下文的调用边界。** 传入已 pin 的输入、术语、文件或规则；写明输出字段、证据要求和长度。`code-review` 的“the sub-agent has no other access to it”是最直白的提醒。
4. **为不同目标选择不同收敛方式。** 审查保持分栏，研究留下可引用文件，长任务回写 ticket/branch/pointer，设计探索由 parent 比较并推荐。不要把所有返回拼成一段无结构总结。
5. **把罕见编排分支下沉。** 主 `SKILL.md` 保留每次都需要的流程和 vocabulary；把只在特定条件触发的复杂 prompt 放进 sibling reference，并写清触发 pointer。这既降低 context load，也让子代理协议有单一来源。
6. **真实的 dispatch 是 context boundary。** [`writing-for-agents/SKILL.md`](../../skills/productivity/writing-for-agents/SKILL.md#L49) 指出，只有跨真实 context 边界（a hand-off or a subagent dispatch）才能真正隐藏后续步骤，抑制 premature completion；inline call 会把后续步骤留在 context 里，什么也清不掉。因此，不要仅为了拆文本而伪造 subagent，应该在确有独立工作和上下文边界时才派发。
7. **派发时要主动要一个新窗口，而不是继承当前对话。** 边界是“新 context”才成立；fork 把父上下文原样带进去，边界就名存实亡。2026-10 #1341 把这条写成所有 dispatch 点的一致措辞，正是为了防止 harness 的默认行为悄悄破坏设计。
