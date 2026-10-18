# 需求工程各阶段分别用哪个 skill？

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [嵌入指南](./embed-into-existing-system.md) · [压榨指南](./max-leverage.md)

本页自包含，可与主回答独立阅读。讨论对象是 Matt Pocock 的 agent 技能体系（以斜杠命令或模型自动调用的 SKILL.md 技能）。使用前提：技能已做用户级全局安装（装在主目录、对所有项目可见）且能被 harness 发现；发现不到（斜杠命令不存在、agent 不知道该技能）时先当故障告警、排查安装，不要让 agent 凭空模仿技能行为。判断标准不是 skill 在哪个目录，而是它处在"意图 → 计划"流水线的哪个位置、以及它消化的是哪类未知。下面按三层整理：核心接力、辅助工具、以及不属于需求工程的部分。

## 第一层：核心接力（意图澄清到初步计划）

| Skill | 需求工程中的角色 | 关键机制 |
| --- | --- | --- |
| `/grill-with-docs` | 意图澄清的默认入口 | 逐轮 frontier 面试（每轮问全所有前置已定、现在就能答的问题，每题附推荐答案）；过程中同步维护 `GLOSSARY.md`（项目术语表）和 ADR（架构决策记录），留下可被后续 agent 消费的记录。无工作目录时换成 `/grill-me`。 |
| `/wayfinder` | 想法大到装不进一次对话（agent session）时的澄清入口 | 把迷雾画成决策 ticket（待解决问题的卡片）地图，一次解决一张；destination（目的地）先行、锁定范围；每张卡标 HITL（必须真人在环）或 AFK（agent 可独自完成），治理 agent 自主权；只产决策，不产交付物。 |
| `/research` | 外部事实调研 | 一手来源、每个结论可溯源、后台 agent 并行跑（主线程继续面试）、落一份带引用的 Markdown。 |
| `/to-questionnaire` | 需求在别人脑子里时 | 不 interview 你关于 subject（答案，你也不知道），而是 interview 你关于 send（发给谁、要拿回什么），产出可异步发出的问卷。 |
| `/prototype` | 必须跑起来才能回答的设计问题 | logic 分支产出双击即开的单文件 demo（含 free-play 自由操作和 guided walkthrough 分步场景），UI 分支产出结构性不同的变体；验证后的决策并入主流程，原型本体归档为决策证据。 |
| `/to-spec` | 把已对齐的对话固化成 spec（规格说明） | 明确禁止重新面试；user stories（用户故事）要求"extremely extensive"（对抗模型偷懒）；Out of Scope（明确不做什么）单列；发布即打 `ready-for-agent` 标签（agent 可直接领取开工）。 |
| `/to-tickets` | 把计划拆成可执行的切片 | 垂直切片（每个 ticket 贯穿数据层到界面到测试，做完即可运行）、显式 blocking edges（必须先完成哪些其他 ticket）、每个 ticket 大小以一个 fresh context window（全新空对话窗口）为限。 |
| `/triage` | 外部原始需求的入口 | 五状态的状态机（待分诊、缺信息、agent 可开工、需人实现、不做）；缺信息时发结构化追问（已确认了什么/仍需要你什么）；被否决的请求记入防复犯档案，避免重复拒绝同类请求。 |

`/grilling`（逐轮面试协议）和 `/domain-modeling`（术语表与 ADR 的词汇层）没有单独列出：它们是被上面这些技能内部调用的共享引擎，一般通过入口技能使用即可。

## 第二层：辅助工具（随取随用）

| Skill | 什么时候用 |
| --- | --- |
| `/handoff` | 要把上下文带到一个干净 session（交接文档落在 OS 临时目录，不切换工作目录）；或要把澄清工作交给同事时。原型代码按 `prototype` 的规则放在被原型化的模块或页面旁，不必为交接搬到别处。它把当前对话压成交接文档，供下一个 agent 无缝接手；同 harness 同目录只是换 session 用 `/compact`。 |
| `/wait-what` | 面试或调研中途，agent 的解释没跟上时，让它用平实英语加 `GLOSSARY.md` 词汇重说。事后纠正，任何技能进行中都能用。 |
| `/setup-matt-pocock-skills` | 每个 repo 一次的前置：配置 issue tracker、triage 标签词汇和领域文档布局。`/to-spec`、`/to-tickets`、`/triage`、`/wayfinder`（以及 `/code-review`、`/implement-spec`）依赖它。 |
| `/ask-matt` | 忘了下一步该走哪时问它。它是路由，不干活。 |

## 第三层：不属于需求工程

这些技能出现在计划成形**之后**的构建阶段，需求工程阶段不要调用：

`/implement`、`/implement-spec`、`/tdd`、`/code-review`、`/pr`、`/retro`、`/diagnosing-bugs`、`/improve-codebase-architecture`。

两个容易犹豫的：`/codebase-design` 是深模块设计词汇（模块、接口、缝），属于 spec 里写实现决策时的下游参考，不是需求澄清工具；`/wizard` 生成的是"只有人能做的步骤"的引导脚本（配密钥、开权限、点第三方后台），在计划落地后的部署阶段才出场，但它反过来提醒你一件事：访谈智能体应用需求时，"哪些环节必须有真人参与"本身就是该问清楚的问题。

`/teach`（多 session 概念学习）与 `/writing-for-agents`（写技能与 agent 文档）与本阶段无直接关系，故未列入上表。至此归位清点：第一层八行（外加 `/grill-me` 作为 `/grill-with-docs` 的无目录变体）、第二层四个、第三层十二个（八个构建阶段技能、两个易犹豫、两个无关）、再加两个共享引擎（`/grilling`、`/domain-modeling`），全套二十七个技能无一遗漏。

## 一张路线图

三条入口：路线 A、B 的初步计划在 `/to-spec` 加 `/to-tickets` 成形；路线 C 不经过它们，直接进构建。

- **路线 A，想法装得进一次对话**：`/grill-with-docs` 面试澄清，途中按问题类型派探针（`/research`、`/to-questionnaire`、`/prototype`，原型经 `/handoff` 往返），然后 `/to-spec` → `/to-tickets` → 构建阶段。
- **路线 B，想法装不下**：`/wayfinder` 画决策地图，一次解决一张，地图清晰后 → `/to-spec` → `/to-tickets` → 构建阶段（不直接进构建）。
- **路线 C，外部涌入的原始请求**：`/triage` 产出 agent-ready brief，由构建阶段直接领取（不经 `/to-spec`）。

已经有一套自己的需求/意图生产流程（PRD、RFC、设计评审、自建 tracker 等，形态不限）时，不要整套照搬上面的映射，按功能位逐个嵌入，见[嵌入指南](./embed-into-existing-system.md)。
