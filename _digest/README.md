# Skills 体系解读

这是对 [mattpocock/skills](https://github.com/mattpocock/skills) 的结构化解读。它不逐句翻译 `SKILL.md`，而是回答四个更大的问题：这套系统怎样组织工作、为什么这样拆 skill、上下文怎样跨 session 流动，以及这些设计如何迁移到别的 agent 系统。

> **一句话理解：** 这是一组小而可组合的工作协议。人保留目标和决策权，skill 约束过程，artifact 保存跨上下文状态，router 负责把不同起点接到合适的流程上。

## 五分钟心智模型

大多数功能开发沿一条主线前进：

```text
想法
  → grill-with-docs：澄清目标、术语和决定
  → 小工作：implement
  → 大工作：to-spec → to-tickets → 每个 ticket 用 fresh context implement
     （整份 spec 想一次跑完时改用 implement-spec：task graph + frontier 并发 + integration branch）
  → implement 内部：tdd → code-review → commit
  → 收尾：pr 塑形 PR body；retro 把这次 session 的摩擦变成下一次更好的环境
```

其他入口不会另造一套流程，而是在合适的位置汇入：

- 原始 bug report 或外部请求由 `triage` 变成 agent-ready issue。
- 难复现的问题由 `diagnosing-bugs` 建立证据闭环。
- 一个 session 装不下的模糊目标由 `wayfinder` 逐步消除决策迷雾，再进入 `to-spec`。
- 需要运行才能回答的问题交给 `prototype`；需要查证的事实交给 `research`。

整套系统靠四条原则保持可控：

| 原则 | 解决什么问题 | 去哪里深入 |
|---|---|---|
| **调用边界** | 谁能触发 skill，以及 context load 和人的记忆成本如何权衡 | [调用模型](./system/invocation-model.md) |
| **流程与 gate** | agent 何时可以从理解进入行动，何时必须停下补证据 | [Decision Gate](./patterns/decision-gates.md) |
| **Artifact Boundary** | spec、ticket、ADR、handoff 各保存什么，何时可以清空 context | [Artifact Boundary](./patterns/artifact-boundaries.md) |
| **单一来源与按需加载** | 如何复用规则而不复制，如何控制常驻上下文 | [Patterns 总览](./patterns/README.md) |

完整图景见 [系统总览](./system/README.md)。不知道该找哪个 skill 时，直接看 [技能索引](./skills/README.md)。

## 选择阅读深度

### 只用五分钟

读 [系统总览](./system/README.md)。它把主流程、入口、共享能力和 artifact 放在同一张地图上。

### 用二十分钟建立结构

1. [系统总览](./system/README.md)：先知道各层分别负责什么。
2. [Patterns 总览](./patterns/README.md)：理解六个反复出现的设计模式。
3. [技能索引](./skills/README.md)：按手头情境找到具体入口。

### 深入设计原理

1. [调用模型](./system/invocation-model.md)：user-invoked 与 model-invoked 如何塑造依赖图。
2. [设计哲学](./system/design-philosophy.md)：predictability、progressive disclosure 和 single source of truth。
3. [SKILL.md 结构解剖](./system/skill-anatomy.md)：这些原则怎样落到文件结构和 prompt 组织上。
4. [安装机制](./system/installation.md)：同一组 skill 如何按 harness 的自动更新能力分发。

## 按问题找入口

| 你想理解什么 | 先读 | 再读 |
|---|---|---|
| 这套系统整体怎样运转？ | [系统总览](./system/README.md) | [Skill Graph](./patterns/skill-graph.md) |
| 我现在该用哪个 skill？ | [技能索引](./skills/README.md) | [`ask-matt`](./skills/engineering/ask-matt.md) |
| 为什么要拆成这么多小 skill？ | [Skill Graph](./patterns/skill-graph.md) | [Thin Wrapper](./patterns/thin-wrapper.md) |
| 为什么换 session 后还能继续？ | [Artifact Boundary](./patterns/artifact-boundaries.md) | [`handoff`](./skills/productivity/handoff.md) |
| 怎样防止 agent 跳步骤或过早宣布完成？ | [Decision Gate](./patterns/decision-gates.md) | [`diagnosing-bugs`](./skills/engineering/diagnosing-bugs.md) |
| 什么时候值得用 subagent？ | [Subagent Orchestration](./patterns/subagent-orchestration.md) | [`code-review`](./skills/engineering/code-review.md) |
| 怎样写自己的 skill？ | [`writing-for-agents`](./skills/productivity/writing-for-agents.md) | [SKILL.md 结构解剖](./system/skill-anatomy.md) |

## 目录边界

```text
_digest/
├── system/          系统级机制与总览
├── skills/          promoted skill 的逐项解读
│   ├── engineering/
│   └── productivity/
├── patterns/        跨 skill 重复出现的设计模式与图
└── _change_log/     上游演进记录，不混入当前行为说明
```

`_digest` 是解释层，不是行为的单一事实来源。当前行为以仓库中的 `skills/**/SKILL.md` 为准；解读与源码发生冲突时，应修正解读。历史变化只记录在 [`_change_log`](./_change_log/README.md)，当前页尽量保持无时间依赖。

姊妹目录 `_faq_on_digest/` 用问答形式处理更具体的疑问。
