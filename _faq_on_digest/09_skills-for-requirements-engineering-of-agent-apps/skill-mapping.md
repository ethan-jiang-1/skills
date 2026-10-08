# 需求工程各阶段分别用哪个 skill？

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [ask-matt 路由](../../skills/engineering/ask-matt/SKILL.md)

判断标准不是 skill 在哪个 bucket，而是它处在"意图 → 计划"流水线的哪个位置、以及它消化的是哪类未知。下面按三层整理：核心接力、辅助工具、以及不属于需求工程的部分。

## 第一层：核心接力（意图澄清到初步计划）

| Skill | 需求工程中的角色 | 关键机制 |
| --- | --- | --- |
| `/grill-with-docs` | 意图澄清的默认入口 | 逐轮 frontier 面试；过程中同步维护 `GLOSSARY.md` 和 ADR，留下可被后续 agent 消费的记录。无工作目录时换成 `/grill-me`。 |
| `/wayfinder` | 想法大到装不进一个 session 时的澄清入口 | 把迷雾画成决策 ticket 地图，一次解决一个；destination 先行锁定范围；每个 ticket 标 HITL/AFK，治理 agent 自主权；只产决策，不产交付物。 |
| `/research` | 外部事实调研 | 一手来源、每个结论可溯源、后台 agent 并行跑、落一份带引用的 Markdown。 |
| `/to-questionnaire` | 需求在别人脑子里时 | 不 interview 你关于 subject（你也不知道），而是 interview 你关于 send（发给谁、要拿回什么），产出可异步发出的问卷。 |
| `/prototype` | 必须跑起来才能回答的设计问题 | logic 分支产出双击即开的单文件 demo（含 free-play 和 guided walkthrough），UI 分支产出结构性不同的变体；验证后的决策 fold 回主流程，原型归档为 primary source。 |
| `/to-spec` | 把已对齐的对话固化成 spec | 明确禁止重新面试；user stories 要求"extremely extensive"；Out of Scope 单列；发布即打 `ready-for-agent`。 |
| `/to-tickets` | 把计划拆成可执行的切片 | 垂直切片（贯穿 schema 到 UI 到 tests）、显式 blocking edges、每个 ticket 大小以一个 fresh context window 为限。 |
| `/triage` | 外部原始需求的入口 | 五状态状态机；needs-info 模板结构化收集缺失信息；`.out-of-scope/` 防止重复拒绝同样的请求。 |

`/grilling` 和 `/domain-modeling` 没有单独列出：它们是被上面这些 skill 内部调用的共享引擎（面试协议、词汇层），一般通过入口 skill 使用即可。

## 第二层：辅助工具（随取随用）

| Skill | 什么时候用 |
| --- | --- |
| `/handoff` | 在主线程和 `/prototype` 之间往返（原型在独立目录，正适合 handoff）；或要把澄清工作交给同事、新 session 时。 |
| `/wait-what` | 面试或调研中途，agent 的解释没跟上时，让它用平实英语加 `GLOSSARY.md` 词汇重说。事后纠正，任何 skill 内部可用。 |
| `/setup-matt-pocock-skills` | 每个 repo 一次的前置：配置 issue tracker、triage labels 和领域文档布局。`to-spec`、`to-tickets`、`triage` 硬依赖它。 |
| `/ask-matt` | 忘了下一步该走哪时问它。它是路由，不干活。 |

## 第三层：不属于需求工程

这些 skill 出现在计划成形**之后**的构建阶段，需求工程阶段不要调用：

`/implement`、`/implement-spec`、`/tdd`、`/code-review`、`/pr`、`/retro`、`/diagnosing-bugs`、`/improve-codebase-architecture`。

两个容易犹豫的：`/codebase-design` 是深模块设计词汇，属于 spec 里写 Implementation Decisions 时的下游参考，不是需求澄清工具；`/wizard` 生成的是"只有人能做的步骤"的引导脚本（配密钥、开权限、点第三方后台），在计划落地后的部署阶段才出场，但它反过来提醒你一件事：访谈智能体应用需求时，"哪些环节必须有真人参与"本身就是该问清楚的问题。

## 一张路线图

```
想法（装得进一个 session）          想法（装不下）              外部涌入的原始请求
        │                              │                              │
        ▼                              ▼                              ▼
 /grill-with-docs ──┐           /wayfinder（决策地图）          /triage（agent brief）
                    │                  │ 地图清晰                        │
   探针：/research  │  /to-questionnaire                └──────────┬──────────┘
        /prototype（经 /handoff 往返）  │                           │
                    │                  ▼                           ▼
                    └──────────►  /to-spec ──► /to-tickets ──► 构建阶段
                                  （初步计划在此成形）
```
