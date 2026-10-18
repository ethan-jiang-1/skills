# 哪些 skill 适合智能体应用的需求工程（摸清意图、调研、澄清，并形成初步计划）？

> [FAQ 首页](../README.md) · [问题原文](./question.md)

本文讨论的是 Matt Pocock 的 agent 技能体系：一组以斜杠命令（如 `/grill-with-docs`）调用、或由模型按描述自动调用的 SKILL.md 技能，分 engineering（工程）与 productivity（效率）两组。本页自包含：所有术语在首次出现处就地解释，链接仅作延伸阅读，不读仓库其他内容也能直接使用。

## 使用前提：先安装，并确认可被发现

本文提到的技能不是模型内置能力，而是一个个 SKILL.md 文件，必须先安装到你的 agent 运行环境（harness）里。全文假定**用户级全局安装**：技能装在你的主目录下、对所有项目可见，而不是只装进某一个仓库。安装有两条公开路线，选一条装齐本文用到的技能即可（不要两条都装，每条 skill 会出现两遍）：Claude Code 插件；`npx skills@latest add mattpocock/skills`。本机采用的用户级全局形态是在后者上加 `-g`（canonical 落在 `~/.agents/skills`；这是本机约定，不在 install-block 的两条路线内）。本仓库维护者还可用 `scripts/link-skills.sh` 把 checkout 软链进本机 harness 目录（dev-only，不是受支持的第三条路线，见 [01](../01_how-to-install-only-some-skills/answer.md)）。两条公开路线与维护者脚本的适用面、更新机制见 [04](../04_the-correct-way-to-install/answer.md) 与 [06](../06_how-to-update-global-and-project-skills/answer.md)。

装完做一次可发现性检查：开个会话输入 `/ask-matt` 或 `/grill-me`，能出现并被执行，就说明 harness 发现了它们；也可以问 agent 它有哪些 model-invoked 技能（user-invoked 技能不在模型目录里，只能靠斜杠命令验证）——原句“直接问 agent”只对前者成立，见下句警告"你有哪些可用技能"。**发现不到就当故障告警，先修安装再继续**：斜杠命令不存在、或 agent 表示不知道某技能时，停下来核对安装（技能目录在不在、harness 的发现机制覆盖没覆盖到它），不要硬往下走，更不要让 agent 凭对话印象"假装"执行某个技能，没有协议约束的模仿只会产出普通回答。

安装和项目配置是两回事：安装（每台机器一次）让 harness 发现技能；每个 repo 再跑一次 `/setup-matt-pocock-skills`（见下文直接回答），让技能发现这个 repo 的 tracker 与文档布局。两者都就位，下文的流程才跑得通。

## 直接回答

需求工程（想法还模糊时，摸清、调研、澄清智能体应用要做什么，并产出一份能开工的初步计划）正好是这套体系主流程"想法 → 上线"的前半段，六个技能接力：一个澄清入口（第 1 条）、三个按问题类型选用的探针（第 2 条）、两个计划技能（第 3 条）：

1. **`/grill-with-docs` 澄清意图。** 一场逐轮推进的访谈：每轮把"当前所有前置已定、现在就能答"的问题一次问全（该体系称为 frontier），每题附推荐答案；能查到的事实（读代码、查文档）agent 自己去查，只有要人拍板的决策才问你。定下的术语随手写进项目术语表 `GLOSSARY.md`，难逆转的决策写成 ADR（架构决策记录，一两句话记录"决定了什么、为什么"）。不在任何工作目录里就用 `/grill-me`（同一个面试引擎，不留文档）。
2. **三个探针，补齐对话回答不了的部分**（按问题类型选用，见下文"什么时候这样做"第 2 条）：`/research`、`/to-questionnaire`、`/prototype`。
3. **`/to-spec` 加 `/to-tickets`，把结论固化成初步计划。** spec（规格说明，后续实现的消费契约）只编译已对齐的对话、明确禁止重新面试，发布时打上 ready-for-agent 标签（agent 可直接领取，无需再人工澄清）；tickets 把 spec 拆成垂直切片（每个 ticket 贯穿数据层、界面到测试，做完即可运行）的工作单元，每个显式声明 blocking edges（必须先完成哪些其他 ticket）。

在此之上还有一个项目级前置：每个 repo 跑一次 `/setup-matt-pocock-skills`，配置 issue tracker（任务与缺陷的追踪系统，GitHub Issues 这类）用哪个、triage 标签叫什么、领域文档放哪里；需要往 tracker 发布产物或读这份配置的 `/to-spec`、`/to-tickets`、`/triage`、`/wayfinder` 依赖它（`/code-review`、`/implement-spec` 同样要求这份配置），本文其余技能不需要。

两个换挡条件：想法大到装不进一个 agent session（一个全新空对话窗口能承载的工作量）时，澄清入口换成 `/wayfinder`；需求不是你提的、而是外部涌进来的原始请求时，从 `/triage` 进。`/grilling`（逐轮面试协议）和 `/domain-modeling`（术语表与 ADR 的词汇层）是运行在这些技能下面的共享引擎，通常不必单独调用。每个环节怎样用满、压榨出最大能力，见[压榨指南](./max-leverage.md)。

## 什么时候这样做

1. **有个想法，能装进一个 session 聊完** → `/grill-with-docs`。面试把想法问透的同时留下可被后续 agent 消费的记录（术语表与 ADR）。
2. **面试中出现对话回答不了的问题**，按类型派探针：
   - 要查外部事实（模型能力边界、API 文档、定价、context 限制）→ `/research`：后台 agent 只用一手来源调研，每个结论可溯源，产物是一份带引用的 Markdown；主线程继续面试，不用等；
   - 要问的信息在别人脑子里（终端用户的真实期望、合规约束、数据权限）→ `/to-questionnaire`：不问你"答案是什么"（你也不知道），而问你"发给谁、要拿回什么"，产出一份可以异步发出去的问卷；
   - 必须跑起来才知道（状态机手感对不对、模型能不能稳定抽出这个字段、UI 长什么样）→ 用 `/handoff`（把当前对话压成交接文档）切到独立目录，`/prototype` 做一次性验证后把答案带回来；要判断的是"两个候选哪个对"时，各做一个可丢弃原型，同一批输入喂进去比较。
3. **想法大到装不下**（全新智能体应用、巨大的功能面）→ 不用 `/grill-with-docs` 开场，用 `/wayfinder`：把迷雾画成一张决策 ticket 地图（每张 ticket 解决一个明确问题，产出决策而不是交付物），一次解决一张；每张卡标注 HITL（必须真人在环）或 AFK（agent 可独自完成），明确治理 agent 的自主权限；地图清晰后交给 `/to-spec`，不直接开工。
4. **澄清完了，要形成初步计划** → `/to-spec` 把已对齐的对话编译成 spec（不重新面试；user stories（用户故事）要求"extremely extensive"以对抗偷懒；Out of Scope 单列明确不做什么），再 `/to-tickets` 拆成垂直切片 ticket（大小以一个 fresh context window 为限）。到这里"初步计划"成形，之后才进入 `/implement` 等构建阶段；AI 写完之后怎么验收、评估、确保质量，见姊妹篇 [10：验收评估与质量](../10_skills-for-accepting-and-evaluating-ai-built-software/answer.md)。
5. **应用上线后，原始需求从外部涌入** → `/triage` 把 bug report 和 feature request 推过一个五状态的状态机（待分诊、缺信息、agent 可开工、需人实现、不做），缺信息时向报告人发结构化追问（"已确认了什么 / 仍需要你什么"），最终产出 agent 能直接拿起干的 brief（交给 agent 的任务简述），由构建阶段直接领取；被否决的请求记入防复犯档案，避免重复拒绝同类请求。
6. **已经有自己的一套需求/意图生产流程**（PRD、RFC、设计评审、自建 tracker、需求池，形态不限）→ 不要整套搬家。把 skill 当引擎按功能位嵌入：缺澄清就借 /grilling 的 frontier 访谈，缺取证就派 `/research` 后台调研，评审需要实物就 `/prototype`，规格与拆解阶段借 `/to-spec`、`/to-tickets` 的编译纪律；产出写回你流程已有的文档位，skill 不越过你的裁决点。逐个引入，每次只嵌一个。详见[嵌入指南](./embed-into-existing-system.md)。

不要做的事：不要跳过面试直接 `/to-spec`（它只编译已有对话，信息没对齐时产出的是空壳）；不要把 `/wayfinder` 的地图直接连进 `/implement`（这会丢掉决策之间的链接细节，应先过 `/to-spec` 收拢）；不要对 `/to-tickets` 产出的 ticket 再跑 `/triage`（它们天生 agent-ready）；不要为了用这套 skill 另立第二个 tracker 或队列（见[嵌入指南](./embed-into-existing-system.md)）。

## 为什么

- **面试协议自带需求工程的纪律。** frontier 保证不遗漏（跳过已就绪的问题）也不跳跃（问前置未定的问题）；fact/decision 分离保证判断权在人。这条纪律对智能体应用特别值钱：这类项目最容易犯的错，就是拿"模型应该能做到吧"去问需求方。
- **智能体应用特有的一类需求是自主权边界，正好有两层机制接住。** 单次交互层面，/grilling 的 fact/decision 分离就是在划"agent 自己定还是问人"；项目层面，/wayfinder 用 HITL/AFK 给每个决策标注治理级别。锁下来的边界属于难逆转决策，由 /domain-modeling 写成 ADR。
- **可行性问题不是问用户的问题。** "模型能不能稳定做到 X"是事实，走 `/research`（一手来源）或 `/prototype`（跑起来看）解决。`/prototype` 的 logic 分支产出双击即开的单文件 demo，非技术需求方可以亲手操作后再拍板，比文字描述可靠得多。
- **spec 对抗两件事。** 一是对抗重新面试的浪费；二是对抗偷懒：user stories 要求"extremely extensive"。对智能体应用，这份长清单里应包含失败路径：模型答错、不确定、拒绝、产生幻觉时，应用分别怎么表现。
- **/wayfinder 的 "Plan, don't do" 就是需求工程的边界。** 它只产决策、不产交付物，地图清晰即交接；而且迷雾被刻意保留：能写成精确问题才立卡，写不出的留待明确，不预切未知。这正是"摸索意图、形成初步计划"和"开工建造"的分界线。
- **需求澄清不会自动兑现为体验。** 即便意图被彻底问清，也可能在执行阶段走偏成"聊天壳里的附加物"：做的是技术能力落地，不是体验设计落地。对策是流程纪律而不是更多讨论：spec 从用户视角写（`/to-spec`）；形态判断前先查清载体事实（fact 属于 agent 的活）；设计先做成能被反应的东西再拍板（`/prototype`）；验收留一环用户终验。

## 继续阅读

- 本目录延伸：[需求工程各阶段分别用哪个 skill（三层映射表）](./skill-mapping.md)、[已经有一套自己的需求/意图生产流程时的嵌入指南](./embed-into-existing-system.md)、[每个环节怎样压榨最大能力](./max-leverage.md)
- 技能源文件（当前行为）：[ask-matt 路由](../../skills/engineering/ask-matt/SKILL.md)、[grilling 面试协议](../../skills/productivity/grilling/SKILL.md)、[wayfinder 决策地图](../../skills/engineering/wayfinder/SKILL.md)
- 系统背景（可选）：[Skill Graph 模式](../../_digest/patterns/skill-graph.md)、[完整工程工作流 FAQ](../05_comprehensive-install-for-serious-engineers/answer.md)
