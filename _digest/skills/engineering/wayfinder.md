# wayfinder

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/wayfinder/SKILL.md)

## 一句话

**导航框架**——用于大到一个 agent session 装不下的工作。把工作画成 tracker 上的一张**共享地图**（`wayfinder:map` 标签的 issue），然后一次解决一个 **decision ticket**，直到通往 **destination（目的地）** 的路线清晰。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：两种模式——**Chart the map**（带来一个模糊的想法）或 **Work through the map**（传一个 map URL/编号，可选一个 ticket）
- 硬性规则：**一个 session 只解决一个 ticket**（research tickets 除外）
- 备注：本文沿用 `/skill` 式斜杠记法描述路由；skill 正文里的 operative 调用自 2026-09 #878 起统一为 `Call the Skill tool with "name"`（见[调用模型](../../system/invocation-model.md)）

## 核心机制

Wayfinder 的核心隐喻是**地图**。用户带来一个模糊的想法，agent 把它画成一张导航图，然后逐步消除迷雾。

### 两种调用模式

**Chart the map（画图，6 步）：**
1. 用 `/grilling` + `/domain-modeling` **命名 destination**——先定终点，终点锁定范围
2. **广度优先**（breadth-first）画 frontier，浮出所有待决策问题。**No-fog early exit**：如果画图过程没浮出任何迷雾（路线已经清晰），停下来问用户要不要继续——不需要地图
3. 创建 map issue，body 含五个 section
4. 为可明确表述的问题创建子 ticket，第二轮接线 blocking edges；交叉引用也在这轮写，且只用真实 issue id——占位 `#<n>` 会自动链到无关 issue
5. **并行 fire `/research` subagent**——所有 research ticket 一起解决，每个 subagent 用全新 context window；research 分支只 push，**不开 PR**，它永远不会被 merge
6. 停——charting 一个 session 内不解决任何 ticket

**Work through the map（沿着地图走，5 步）：**
1. 加载 map（低分辨率视图）
2. 挑选并 **claim** 一个 frontier ticket（第一个无 blocker、未分配的子 ticket）
3. 解决它——先按 `wayfinder:<type>` 标签判断这是 research / prototype / grilling / task 中的哪一种（正文不写类型），再按需 zoom 进相关 ticket，调用 Notes 里写的 skill
4. 记录答案到 resolution comment，close issue，追加到 Decisions-so-far
5. 把迷雾 graduate 成新 ticket；超出 destination 的 ticket 标记 out of scope

### Map body 的五个 section

- **Destination（目的地）**— 走到地图尽头长什么样。每个 session 都先回到这里定位
- **Notes** — 领域、要 consult 的 skill、固定偏好
- **Decisions so far** — 已关闭 ticket 的索引，每个一行 gist
- **Not yet specified（待明确）**— "迷雾"——还没清晰到能写成问题的未来决策
- **Out of scope** — 明确排除在 destination 之外的工作

**Refer by name**：人和 agent 读到的一切（叙述、Decisions-so-far）都用 **名字**（ticket 标题）引用，永远不用裸的 id/编号/slug。一墙 `#42 #43 #44` 没法读，名字一眼就能扫。这是 map 与人沟通的 UX 规则。

### Ticket 类型（每种带 `wayfinder:<type>` 标签）

| 类型 | 交互 | 说明 |
|---|---|---|
| research | **AFK**（agent 独自） | 用 `/research` subagent 解决，查一个事实 |
| prototype | **HITL**（人在环） | 用 `/prototype` 产出一个粗糙 artifact 给人反应 |
| grilling | **HITL** | 用 `/grilling` + `/domain-modeling` 与人对话。**默认类型** |
| task | HITL 或 AFK | 阻塞某个决策的手动工作 |

HITL（human in the loop）vs AFK（away from keyboard）是 wayfinder 引入的治理概念：哪些决策 agent 可以自己定，哪些必须有真人参与。**一个 grilling agent 自己回答自己的问题就是越界了。**

2026-10（v1.3.2，#1181）明确了一条标签纪律：map 和 ticket 只带 `wayfinder:` 系列标签，**绝不打 `ready-for-agent` 之类的 triage 标签**——它们是决策，不是实现工作。解 ticket 时也要先读 `wayfinder:<type>` 标签判断类型，因为正文从不声明类型。

## 设计意图

Wayfinder 解决的是"一个 session 装不下"的问题。它刻意**不交付**——"Plan, don't do"：除非 Notes 里覆盖，wayfinder 只产决策，不产 deliverables。它和主流程的分工是：map 清晰之后，**hand off 给 `/to-spec` → `/to-tickets` → `/implement`**，而不是自己开建。

关键设计选择：
- **"Plan, don't do" 是最根本的边界**——它是规划框架，不是执行框架。真正构建走主流程。
- **迷雾是被刻意保留的不完整**——"fog or ticket" 测试：能不能把问题表述成精确的问题？不能就留在迷雾里，不预切未知。
- **map 是 index，不是 store**——决策活在 tickets 里，map 只存 gist 和链接。"refer by name"：永远用链接的标题而不是裸 ID。**资产（解决 ticket 时产出的文件）从 issue 链接，不粘贴进 body。**
- **HITL/AFK 分类治理了 agent 的自主权限**——research（AFK）让 agent 全自主，grilling（HITL）强制真人参与。
- **destination-first**——命名目的地这一步 fix 了 scope。迷雾、out-of-scope、frontier 全都绕着 destination 转。
- **并行 session**——用户可能并行跑多个无 blocker 的 ticket，所以 tracker 可能被其他 session 并发编辑。别假设它是稳定的。

## 依赖关系

- **依赖**：`grilling`、`domain-modeling`、`research`、`prototype`（作为 sub-agent/工具调用）；`setup-matt-pocock-skills`（tracker 配置，未配置时回退到本地 markdown）
- **被依赖**：map 清晰后 hand off 给 `to-spec` → `to-tickets` → `implement`
- **独立可用**：需要配套 skill 才能完整工作

## 关键洞察

1. **wayfinder 是最接近"产品经理"角色的 skill**。它不写代码，它把一团迷雾变成一个可执行的决策序列。这在 agent skill 体系里是独一无二的定位。
2. **"destination" 比泛化的 "goal" 更适合地图隐喻**。目的地是固定的导航终点，让 out-of-scope、frontier 和 fog 都有同一个范围锚点。
3. **HITL/AFK 是 agent 治理的关键机制**。不是所有事情都该让 agent 自主做——grilling 明确要求真人在环。这套分类学是理解 agent 自主边界的钥匙。
4. **一次一个 ticket 的节奏是有意为之**——每个 session 只解决一个决策，保证每步都是真人对一个清晰问题的判断，而不是 agent 一路狂奔。
