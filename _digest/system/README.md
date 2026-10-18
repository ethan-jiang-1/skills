# 系统总览

## 一句话

这套系统不是一个接管开发全过程的大框架，而是一张由小协议组成的工作图：每个 skill 只负责一种稳定的状态转换或共享纪律，router 选择路径，artifact 承接跨 session 状态，人保留不可代替的判断。

![从意图到交付的技能图](../patterns/figures/skill-graph.svg)

## 六个层次

| 层次 | 它负责什么 | 主要材料 |
|---|---|---|
| **分发** | skill 怎样进入 Claude Code、Codex 或其他 harness | [安装机制](./installation.md) |
| **可达性** | 人或模型谁能触发 skill，谁能复用谁 | [调用模型](./invocation-model.md) |
| **路由与编排** | 从当前情境选择流程，并把多个小 skill 组成工作图 | [Skill Graph](../patterns/skill-graph.md) |
| **行为约束** | 用步骤、completion criterion 和 failure exit 约束状态转换 | [Decision Gate](../patterns/decision-gates.md) |
| **持久状态** | 用 spec、ticket、ADR、research note 和 handoff 跨越 context boundary | [Artifact Boundary](../patterns/artifact-boundaries.md) |
| **共享语言** | 用领域词汇、模块设计词汇和复用引擎减少重复 | [设计哲学](./design-philosophy.md) |

把这六层分开很重要。安装成功不等于模型会主动调用；模型能调用不等于流程知道下一站；流程写清楚也不等于状态能跨 session 保存。每一层解决不同问题。

## 主流程怎样工作

### 0. 一次性前置配置

`setup-matt-pocock-skills` 选择 issue tracker、triage 标签和文档位置。它把后续 skill 共同依赖的项目约定外化，避免每个流程重新询问。

### 1. 先形成共同理解

有代码库时从 `grill-with-docs` 开始。它复用 `grilling` 的访谈协议，并让 `domain-modeling` 把稳定术语写进 `GLOSSARY.md`、把难以逆转的决定写成 ADR。

此时的产物不是代码，而是足以指导下一步的共同理解。事实由 agent 查，方向由人决定。

### 2. 按工作规模选择边界

| 情况 | 路径 | 为什么 |
|---|---|---|
| 一个 context 能完成 | `implement` | 保留当前讨论，不额外制造交接成本 |
| 需要多个 context | `to-spec` → `to-tickets` | 先稳定整体意图，再切成 fresh context 可消费的 vertical slice |
| 整份 spec 想一次跑完 | `implement-spec` | 把 tickets 当 task graph，在 integration branch 上并发实现并统一收口 |
| 目标仍处在大范围迷雾中 | `wayfinder` → `to-spec` | 先解决决策问题，不把未知伪装成实施计划 |

`to-spec` 保存整体意图；`to-tickets` 保存可独立验证的切片和 blocking edge。两者不是同一份信息的不同格式，而是面向不同消费者的 artifact。

### 3. 在局部反馈循环中实现

`implement` 是编排层：在预先同意的 seam 上驱动 `tdd`，完成后让 `code-review` 从 Standards 和 Spec 两个正交角度检查，再提交。它不复制测试或审查规则，而是决定何时调用这些共享能力。

多 ticket 工作中，每个 `implement` 从 fresh context 开始。ticket 因而必须足够完整，可以替代上一个聊天窗口；同时又不能复制整个项目历史。

整份 spec 想一次跑完时，`implement-spec` 是同一层的并行替代：tickets 当作 task graph，implementer subagent 跨 ready frontier 并发，最后在 integration branch 上统一跑一次 `code-review`。收尾有两个新动作：写 PR 时 `pr` 负责 body 的形状（Summary / Evidence / Merge Danger），session 结束时 `retro` 把这次摩擦变成下一次更好的环境。

## 其他起点怎样汇入

| 起点 | 入口 | 汇入位置或产物 |
|---|---|---|
| 外部 bug report、feature request、PR | `triage` | agent-ready issue → `implement` |
| 难复现 bug 或性能回退 | `diagnosing-bugs` | 可重复证据、回归测试；必要时产生架构改进方向 |
| 需要运行才能回答的设计问题 | `prototype` | 经验证的决定 → 回到原讨论或 spec |
| 需要一手资料的事实问题 | `research` | 带 citation 的 Markdown artifact → 回到思考流程 |
| 代码库长期变难改 | `improve-codebase-architecture` | deepening 候选 → `grill-with-docs` |
| 要跨 harness、跨目录 repo、交给同事，或 mid-phase 分叉（同 harness 同目录换 session 用 `/compact`） | `handoff` | 可携带的交接文档，带已有 artifact 的 pointer |

## 人和 agent 的责任边界

| 人保留 | Agent 承担 |
|---|---|
| 目标、取舍、授权、最终判断 | 环境事实检索、执行步骤、生成证据、维护 artifact |
| 是否接受一个候选设计 | 提供有依据的推荐和明确 trade-off |
| 何时进入高代价或不可逆行动 | 检查 gate predicate 是否已经满足 |

这不是“human in the loop”作为礼貌性确认，而是所有权模型：能查到的事实不打扰人，真正的决定不替人做。

## 三个容易误读的地方

1. **它有主线，但不是严格流水线。** `triage`、`wayfinder`、`prototype`、`research` 和独立工具提供其他入口与旁路。
2. **skill 多，不等于全部常驻 context。** user-invoked skill 由人触发，model-invoked description 才承担持续的模型可见成本；罕见分支再用 disclosed reference 按需加载。
3. **文档不是附属输出。** 在跨 context 工作中，artifact 就是接口；没有明确 owner、consumer 和 reset point 的文档无法承担交接。

## 下一步怎么读

- 想按情境找工具：看 [技能索引](../skills/README.md)。
- 想理解反复出现的设计手法：看 [Patterns 总览](../patterns/README.md)。
- 想理解一个 skill 的文件结构：看 [SKILL.md 结构解剖](./skill-anatomy.md)。
- 想理解为什么体系强调 predictability：看 [设计哲学](./design-philosophy.md)。
