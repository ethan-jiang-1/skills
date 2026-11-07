# ask-matt

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/ask-matt/SKILL.md)

## 一句话

整个 skill 体系的**路由表**——你不知道该用哪个 skill 的时候，输入 `/ask-matt`，它会根据你的情况告诉你该走哪条路。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：无
- 新增 `PHASE-BOUNDARIES.md`：当 agent 在 phase 边界需要决定下一步时，ask-matt 加载决策树。

## 核心机制

`ask-matt` 把体系中所有 user-invoked skill 组织成一张路线图。2026-08 的更新新增了 phase boundary decision tree、三个 standalone 入口（wizard、to-questionnaire、wait-what）、`/grilling` 的直接入口，并收紧了 `/handoff` 的使用场景。2026-09 的更新（v1.3）给主流程装上了"实现的并行分支"（`/implement-spec`）与收尾两件套（`/pr`、`/retro`），并删除了 `/resolving-merge-conflicts`。

2026-10（v1.3.2，#1194）加了一条路由纪律：**在断言某个 skill 做什么、或建议跳过其中某步之前，先读那个 skill 的 SKILL.md**。路由里的一行摘要只用于定位，不作为事实来源。

### 主流程（idea → ship）

1. `/grill-with-docs` — 在有 working directory 时启动 interview + 建领域模型
2. 可选：`/prototype` 旁路（通过 `/handoff` bridge 进出——prototype 活在独立目录，正是 handoff 的用武之地）
3. 分叉：
   - 多 session → `/to-spec` → `/to-tickets`，然后实现方式二选一：
     - 逐 ticket 推进 → 每个 ticket 独立 `/implement`（每个之间 `/clear`）
     - 整份 spec 一口气 → `/implement-spec`：把 tickets 当 task graph，implementer subagent 跨 ready frontier 并发，落在同一个 integration branch 上
   - 单 session → 直接 `/implement`
4. 收尾：代码由 `/tdd` 驱动构建（一个 red-green 切片一次），最后跑 `/code-review`（Standards + Spec 两轴）。`/implement` 对每个 ticket 跑一遍；`/implement-spec` 的 implementer 各自驱动 `/tdd`，在 integration branch 上跑一次 `/code-review`。
5. 当工作以 PR 形式提交时，`/pr` 塑形 PR body：展示改动的最小可视化 + before/after 证据 + one-way/two-way door 判断。它是 model-invoked——agent 写 PR 时自动触发。
6. `/retro` 闭环：构建（尤其是跑偏的构建）之后回看 session，建议改进 agent 的**环境**而非代码——导航指针、自动化检查、code-review 执行的 coding standards、steering 文件、工具。机械错误变成 deterministic check，判断题变成 coding standards，下次构建从更好的环境起步。

主流程 1-3 步在**一个不中断的 context window** 内完成——直到 `/to-tickets` 之前不 `/compact` 不 `/clear`，让 grilling、spec、tickets 都建立在同一个思考上。每个 `/implement` 从 `/clear` 开始。`/retro` 要在看它回看的那个 session 里、`/clear` 之前跑；已经清掉了就让它去读那个 session 的 log。

Smart zone 限制：~150k tokens。如果 session 在 `/to-tickets` 之前接近上限，在最近的 phase boundary `/compact`，不要 push degraded。

### 大型迷雾工作（wayfinder）

→ `/wayfinder` — 把 greenfield 工作画成 decision ticket 的地图，一次解决一个。产 decision 不产 deliverable。map 清晰后 hand off 回主流程的 `/to-spec`。它是 `/grill-with-docs`（单 session 收敛 idea）的对照——wayfinder 用于"一张 session 装不下"的 scale。

### 匝道（外部输入 → 主流程）

- 积压的 bug/request → `/triage` → agent-ready tickets → `/implement`
- 东西坏了 → `/diagnosing-bugs` → 建 loop、修复、回归测试。修完在**同一个 session** 里跑 `/retro`，问什么能预防这个 bug（机械的预防变成 check，判断题进 coding standards）；真正的发现是没有好 seam 来锁死 bug 时，才轮到 `/improve-codebase-architecture`。（2026-09 #1121：旧措辞"post-mortem hand off 给 improve-codebase-architecture"已删除——该 hand-off 早在 #880 就从 diagnosing-bugs 中移除，router 在下一批同步（0005→0006，相隔约两周）就追平了。）
- **边界**：triage 只处理你没创建、原始进入的东西。`/to-tickets` 产出的 ticket 已经 agent-ready——**不要 triage**。

### 代码健康

`/improve-codebase-architecture` → 找到 deepening 候选项 → 产生 idea → 进入主流程的 `/grill-with-docs`

### 词汇层（运行在其他 skill 之下）

- `/domain-modeling` — 领域语言
- `/codebase-design` — 深模块设计词汇

### Phase Boundaries（阶段边界）

在两个 phase 之间的**边界**上，ask-matt 加载 `PHASE-BOUNDARIES.md` 中的有序决策树——5 个选项，按顺序问，第一个 yes 就停：

1. **Continue** — 下一 phase 需要当前 session 作为 primary source？或 smart zone 还够（~150k tokens）？→ 继续。grilling → implementation 是标准 case。Continue 不花成本、不丢信息——先排除它。
2. **`/clear`** — 当前 session 里的一切都 disposable？→ 清空窗口。最便宜的移动，但清掉相关 context 就丢了**为什么**。
3. **`/handoff`** — 需要跨 harness（Claude→Codex）、跨目录、发给同事、或 mid-phase 分叉？**只有这四个场景**——handoff 很窄。它买的是**可移植性**——一份能旅行的文件。如果没什么在旅行，你不需要它。
4. **Subagent** — 任务够紧，能 AFK 跑？→ 派给子 agent。自动化 review 是标准 case。
5. **`/compact`** — 否则。树通常落到这里，但它是**最后一个**到达的——不是第一个。前面四个都比它便宜或精确。

**Primary vs secondary source**：Continue 之外的所有移动都把 primary source（原 session）变成了 secondary source（摘要）。摘要 trade：有损但更轻、更小但有更多 room to move。这就是 Continue 排第一的原因——只在 staying 比 saving 更贵时才付损失。

### 独立工具（主流程之外）

- `/grill-me` — 没有 working directory 时的 interview。只是 `/grill-with-docs` 的 stateless 变体——同一个 interview，不留 paper trail。如果你在 working directory 里，用 `/grill-with-docs` 严格更好。
- `/grilling` — interview 原语本身：rounds、frontier、fact 是 agent 的工作、decisions 是你的。`/grill-me` 和 `/grill-with-docs` 是两个有名入口；`/triage`、`/wayfinder`、`/improve-codebase-architecture` 内部都跑它。只在不想带 wrapper 时直接调用。
- `/prototype` — 用 throwaway 代码回答一个设计问题（state model 对不对、UI 长什么样）。LOGIC 分支产出单文件 HTML demo——可直接分享给非开发者。Throwaway 是约束代码怎么写的，不是承诺要删掉；原型提交到 main 之外的 throwaway branch 作为 primary source（路由里记作 `prototype/<name>`，skill 本身不规定分支名）。
- `/wizard` — 只有人类能做的事：配 credential、点第三方 dashboard、跑一次性迁移。**model-invoked**——agent 碰到人机边界时自动触发，不需要你记得它在。
- `/to-questionnaire` — 阻塞你的不在你脑子里、不在 codebase 里，在**别人**脑子里——写问卷发出去。`/grill-me` 的反面：不是 interview 你关于 subject，是 interview 你关于 send。
- `/wait-what` — agent 刚才的消息你没跟上——触发它用简洁英语和 GLOSSARY.md 术语重新表达。事后纠正（`/grill-with-docs` 是事前预防）。
- `/research` — 后台调研。sub-agent 调查 primary source，产出带引用的 markdown。你继续工作。产出物是用来**带进**主流程 `/grill-with-docs` 的——research 提供 input，不代替思考。
- `/teach` — 跨 session 学习一个概念，当前目录当状态化 workspace。
- `/writing-for-agents` — 写 agent 会读的文档的元技能（skill、AGENTS.md、被指向的 doc）。

### 前置条件

`/setup-matt-pocock-skills` — 一次性配置本地的 issue tracker 引用、triage labels、domain docs。`triage`、`to-spec`、`to-tickets`、`code-review`、`implement-spec` 都依赖这份配置——未配置时它们不会硬失败，而是让 agent 告诉你先去跑一次 setup；`wayfinder` 是软依赖——未配 tracker 时回退到本地 markdown。

## 设计意图

`ask-matt` 解决的是 **cognitive load 问题**。当 user-invoked skill 多到记不住时，你需要一个 router——你只需要记住 `/ask-matt` 一个名字，它能告诉你去哪。

这是 `writing-for-agents` 中描述的 router pattern 的典范实现：
- user-invoked（description 不常驻模型索引）
- 列出所有其他 user-invoked skill
- 不是简单列表——而是编排成**流（flow）**，描述 skill 之间的关系和先后顺序

2026-08 新增的 `PHASE-BOUNDARIES.md` 把另一个模糊决策——"阶段之间该做什么"——也结构化了。这张决策树和 skill 路由图是同一种设计：不是给答案，是给**按顺序排列的问题**——问完就知道该走哪条路。

#1194 的读 SKILL.md 规则，本质上是在承认 router 自己的摘要也是会腐化的二手信息。这个仓库已经吃过一次亏：`diagnosing-bugs` 的 post-mortem hand-off 在 #880 被删除，`ask-matt` 的措辞却滞后了两周才在 #1121 追平（见 0005 的记录）。让 router 在关键判断前回到一手文件，比要求它永远保持摘要最新更可靠。

## 依赖关系

- **依赖**：引用了几乎所有 skill。但这些是 prose 引用，不是硬依赖——如果某个 skill 没安装，router 仍然能告诉你该用那个 skill，只是你实际用不了。
  - `PHASE-BOUNDARIES.md`：disclosed reference——在 phase 边界时加载
- **被依赖**：无（user-invoked skill 不能被其他 skill 调）
- **独立可用**：是——它只是文本文档。但引用指向的 skill 不存在的话它就是一张指向不存在目的地的地图。

## 关键洞察

1. **它是整个体系中唯一能看到全局的 skill**。每个 skill 只知道自己的职责和它调用的 skill。`ask-matt` 知道所有 skill 以及它们之间怎么协作。
2. **"Flow" 的概念比 "list" 强大得多**。不是"这里有 N 个 skill 你随便挑"，而是"你现在的情况 → 走这条路 → 第一步、第二步、第三步"。Flow 降低了选择成本。
3. **Phase boundary tree 是"flow"概念在时间维度的延伸**。skill 路由图解决"用什么 skill"，phase boundary tree 解决"什么时候做什么操作"。两者在一起覆盖了 agent session 管理的两个维度。
4. **Context hygiene 被编码进了路由设计本身**。smart zone（~150k tokens）、Continue 优先、handoff vs compact 区分、mid-phase 不中断——这些不是事后贴的提醒，而是 router 的一等公民。
