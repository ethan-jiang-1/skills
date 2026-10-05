# writing-for-agents

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/productivity/writing-for-agents/SKILL.md)

## 一句话

写 agent 会读的文档的**元技能**——不仅限于 skill，而是任何会被 agent 加载的文件（`AGENTS.md`、`CLAUDE.md`、被指针引用的文档）。

## 调用方式

- **model-invoked**（无 `disable-model-invocation`）
- 参数：无
- 纯参考文档——没有步骤，全是概念和规则。
- 当你在写或编辑 skill 时，还会用到 `SKILL-MECHANICS.md`（frontmatter、invocation 选择、router skill 规范）。

## 核心机制

这是一个纯 reference skill。它不定义"做什么"，而是定义"怎么写"。2026-08 的重命名（从 writing-great-skills）标志着受众从"skill 作者"扩大到了"任何 agent 会读的文档"——相同原则适用。核心概念体系：

### Context Pointers（上下文指针）

上下文指针是一个存在于 agent context 内的引用，它命名某个 out-of-context 材料，并编码触发条件。skill 的 description 就是一个；`CLAUDE.md` 里指向某文档的一行也是。**指针的措辞**——而非它指向的内容——决定 agent 是否以及何时触达那个材料。一个弱措辞的指针 + 一个必需的目标 = variance bug：先修指针措辞，实在不行才考虑 inline。

指针做两件事：说明材料是什么，列出应触发加载的**分支**（branch）。每一个字都花 context load，所以 description 要获得比 body 更狠的 pruning。

### The Two Loads（两种负载）

每个文档和指针花掉两种预算中的一种：

- **Context load**：始终加载的材料对 agent 窗口的消耗——每回合花 token、占注意力，无论触发与否。
- **Cognitive load**：对人的消耗——哪些文档存在、什么时候该用哪个。人是索引。不是要最小化的成本——它是人类主动性的代价；在人类判断重要的地方花，在不重要的地方省。

只通过指针才能触达的材料免于 context load（只付指针本身的行）；完全没有指针的材料完全靠 cognitive load。

### Information Hierarchy（信息层级）

文档的内容按"多快需要"分层：

1. **In-file step**：agent 的有序操作，在主体文件中。
2. **In-file reference**：按需查阅的定义、规则、事实。
3. **Disclosed reference**：推到另一个文件、通过 context pointer 加载——可以是同级文件（sibling）也可以通过外部引用。

**Progressive disclosure** 是向下移动的过程——不是为了省 token（虽然也会省），而是为了保护层级结构。**Branching 是最干净的 disclosure 测试**：内联所有分支都需要的，把只有部分分支才用的推到 pointer 后面。

**Co-location** 是层级内的伴侣：一个概念的 definition、rules、caveats 放在同一个 heading 下，而不是散落各处。**Sprawl** 是失败模式：文件太长，即使每行都是活的——attention 在过量行中稀释。

### Steps and Completion Criteria

每个步骤以 **completion criterion**（完成条件）结束——agent 判断"做完了"的条件。两个属性让它成为一个杠杆：

- **Clarity**（清晰度）：agent 能区分做完和没做完吗？模糊的边界（"理解到位了"）邀请 **premature completion**——还没真正完成就开始惦记"做完了"。防御顺序：**先收紧边界**（局部且便宜）；只有当它不可约化地模糊**且**你观察到 rush 行为时，再通过拆分序列把后续步骤藏起来。
- **Demand**（要求量）：它要求多彻底。"每个被修改的 model 都核算过"驱动力远强于"出一个变更列表"。Demand 驱动 **legwork**——agent 在工作中的挖掘行为，潜伏在措辞里而不是写成单独的步骤。

最强的 completion criterion 既可检查又穷尽。

### Leading Words（引导词）

一个已经活在模型预训练中的紧凑概念（*lesson*、*fog of war*、*tracer bullets*），agent 在执行文档时用它思考。当作 token 重复（不是当作句子），它积累分布式定义，用最少 token 锚定一整片行为领域。造一个新词也行（定义清晰就行），但没有预训练先验——你得付定义 token 的代价；先用已有词汇。

它双重锚定。在 body 中锚定**执行**：agent 每次见到这个词会触发同样行为。在 pointer 中锚定**调用**：同一个词出现在你的 prompt、文档、代码里时，agent 会把共享语言链接到材料，更可靠地触达。

寻找用引导词重构的机会。三个地方拼写同一个概念、一个 pointer 花一整句话描写一个想法——每个都是折叠成单个 token 的候选。

### Negation（否定禁令）

靠禁止来引导——"不要做 X"——会把被禁止的行为拉进 context 让它**更可用**，不是更不可用。粉红大象效应：禁止语是一个弱修饰语，被强激活的概念碾压过去，半读起来像是做这件事的指令。治疗：**正向描述**目标行为（"写一行注释"），让被禁的行为永远不被说出口。只有真正无法正向表述的硬护栏才用禁止，且必须配正向目标。

### Pruning（修剪）

- 保持每个含义的 **single source of truth**：一个权威位置，改行为是一处编辑。**Duplication** 是反面——同一含义在多个地方，维护成本翻倍，抬高一个含义在层级中的显眼程度超过它的真实等级。
- **环境也是真相源**——`package.json` scripts、config 文件、目录结构、`--help` 输出——复述它们的文档是 **cache**：一次查询的副本，只在查询昂贵时才值它的负载。Cache agent 自己查得到的东西，留下不成文约定、选择的原因、config 不会自曝的坑。
- **逐行检查 relevance**：这一行还跟文档做的事有关吗？不加检查的默认命运是 **sediment**——因为"加了安全、删了危险"而堆积的陈旧层，直到你得穿过它们才能找到活的。
- **逐句猎杀 no-ops**：模型默认就会做的指令付出负载来说一句废话。测试："删掉这句话，行为会变吗？"一句话失败就删整句，不要只删几个词。测试也是评估引导词的——一个词弱到打不过默认（*be thorough* 而 agent 本来就 pretty thorough）就是 no-op，治疗是换个更强的词（*relentless*），不是换技术。

## 设计意图

`writing-for-agents` 是体系中唯一真正关于"怎么写"的 skill——它是元层。2026-08 的变更核心是**受众扩大**：不再假设读者只是在写 skill，任何文档只要会被 agent 读（`AGENTS.md`、被 pointer 引用的设计文档、skill 自身）都适用同一套原则。

`SKILL-MECHANICS.md` 的存在说明 skill 这个品类确实有自己独特的机制（frontmatter、invocation model、router skill），但这些是"怎么打包"，不是"怎么写"——所以它是独立文件，不污染通用写作原则的 body。

`GLOSSARY.md` 被删除——它的内容已融入 SKILL.md 主体，不再需要 disclosed reference。

## 依赖关系

- **依赖**：自身的 `SKILL-MECHANICS.md`（disclosed reference，仅在写 skill 时需要）
- **被依赖**：`retro`（2026-09 v1.3.0 毕业，其步骤 1 调用它获取写作风格指南）；它的概念也被体系中每个 skill 的设计所依赖
- **独立可用**：是。

## 关键洞察

1. **Predictability（可预测性）是根本美德**——不是输出一样，而是走一样的流程。这个区分至关重要：skill 的目标不是消灭创造力，而是让行为路径可预期。
2. **Leading word 是这个方法论最原创的概念**。它不是技术机制（不是 RAG、不是 tool call），而是认知机制——利用预训练中已经存在的概念来节省 token 并增强一致性。这是"懂模型怎么想"的设计。
3. **"Cache what the agent cannot find by looking"是实用性最强的 pruning 规则**。大量 prompt 复述了 agent 一个 `ls` 或 `cat package.json` 就能查到的东西——这些 cache 迟早过时。只留环境不会自曝的真相。
4. **Negation 是 writing-for-agents 特有的失败模式**。普通技术写作不会遇到粉红大象效应，但 agent 会——因为禁止语和被禁概念在同一个 token 空间里竞争，被禁的那个更具体所以赢。正向措辞不是更礼貌，是更精确。
