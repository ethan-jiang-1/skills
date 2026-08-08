# Decision Gate 模式

## 是什么

Matt 的步骤型 skill 不是把“好习惯”罗列出来，而是在给 agent 写一个带状态、所有者和转移条件的协议。关键动作被放在 **gate** 后：条件没有满足，不能自然地滑进下一阶段。

`writing-for-agents` 将每个 in-skill step 的 completion criterion 定义为可检查、必要时穷尽的“done/not-done”条件，并把它视为对 premature completion 的首要防线。 [来源：`writing-for-agents`](../../skills/productivity/writing-for-agents/SKILL.md#L30-L42) [来源：`writing-for-agents`](../../skills/productivity/writing-for-agents/SKILL.md#L74-L83)

![一个行动 gate 的组成](./figures/decision-gates.svg)

## Gate 的组成

一个有效 gate 通常明确五件事：

| 部件 | 要回答的问题 |
|---|---|
| **State** | 当前处于什么已知状态？ |
| **Owner** | 事实由 agent 查、决定由谁作、行动由谁授权？ |
| **Predicate** | 什么可观察条件允许转移？ |
| **Transition** | 满足后具体做哪一步？ |
| **Exit** | 条件不满足时停止、请求什么信息或走哪条分支？ |

这让 skill 的约束落在行为发生的地方，而不是靠结尾一条笼统的“请谨慎”。

## 源码中的三种形式

### 硬性证据 gate：先有 red，再谈 hypothesis

`diagnosing-bugs` 将“tight 且 red-capable 的单一命令已实际运行”写为 Phase 1 completion criterion；没有它就不能进入 Phase 2，更不能在读代码后直接猜原因。无法建立 loop 时，流程要求列出已尝试项并向用户请求环境、artifact 或临时 instrumentation。 [来源：`diagnosing-bugs`](../../skills/engineering/diagnosing-bugs/SKILL.md#L47-L60)

这是一条很强的抽象：把“不要过早猜测”从价值观变成可执行的 `command + output + assertion` 前置条件。

### 人类决策 gate：事实可代查，方向不可代选

`grilling` 的所有权划得很清楚：环境中能找到的 fact 由 agent 查；decision 属于用户；每轮问完整个 frontier（所有前置已 settle 的决策），每题带推荐答案；没有共同理解之前不行动。 [来源：`grilling`](../../skills/productivity/grilling/SKILL.md#L6-L12) `triage` 同样要求先提出推荐并等待 maintainer 方向，再验证 claim、必要时再 grill。 [来源：`triage`](../../skills/engineering/triage/SKILL.md#L68-L90)

这避免了 agent 把“可研究的不确定性”和“必须由人确认的选择”混为一谈。

### 状态机 gate：对象先进入可声明的状态

`triage` 规定每个 issue 必须恰有一个 category role 和一个 state role，并显式给出从 `needs-triage` 出发以及 `needs-info` 回流的转移。 [来源：`triage`](../../skills/engineering/triage/SKILL.md#L24-L45) `wayfinder` 也不把模糊但在 scope 内的东西伪装成 ticket：能精确表述的问题才进入 ticket，否则留在 fog；除 research ticket 外，一个 session 最多解决一个 ticket。 [来源：`wayfinder`](../../skills/engineering/wayfinder/SKILL.md#L82-L105)

状态名把“目前能做什么”外化了，因而支持恢复、并发和审计，而不用依赖某个聊天窗口还记得发生过什么。

## 如何借用这个模式

1. 找出 agent 最常“跳过”的步骤，不要先加更多提醒，先为它写一个可检查的 gate。
2. 让 gate 的 predicate 能被工具输出、artifact、用户确认或状态标签证实；“感觉已经理解”不是 predicate。
3. 每个 gate 都要写失败出口。例如诊断没有 repro 时，下一步是索取什么，而不是继续分析。
4. 当行为分支很多时，把它们建模为状态机或 frontier，而不是长段落的例外条款。

## 何时不该加 gate

并非每个小动作都要停顿。`writing-for-agents` 的取舍是先收紧 completion criterion；只有当后续步骤确实诱发提前完成、且单靠 criterion 仍不能解决时，才按 sequence 拆 skill。 [来源：`writing-for-agents`](../../skills/productivity/writing-for-agents/SKILL.md#L46-L51) Gate 的目标是保护高代价、不可逆或容易自欺的转移，不是把 agent 变成每一步都要征询的工作流引擎。
