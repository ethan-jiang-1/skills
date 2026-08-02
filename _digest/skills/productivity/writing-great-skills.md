# writing-great-skills

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/productivity/writing-great-skills/SKILL.md)

## 一句话

写 skill 的**元技能**——定义了一套词汇表和原则，让 skill 变得可预测（predictable）。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：无
- 纯参考文档——没有步骤，全是概念和规则。

## 核心机制

这是一个纯 reference skill。它不定义"做什么"，而是定义"怎么写"。核心框架由几个关键概念组成：

### 信息层级（Information Hierarchy）

skill 的内容按"需要被立即看到"的程度分层：

1. **In-skill step**：有序的操作步骤，在 `SKILL.md` 里。每个步骤有 completion criterion。
2. **In-skill reference**：定义、规则、事实，也在 `SKILL.md` 里。按需查阅。
3. **Pointer 后的 reference**：通过 context pointer 才加载；可以是仍属于该 skill 的 disclosed reference，也可以是 skill 系统外的 external reference。

往下一层（progressive disclosure）就省 context，但可能藏得太深。这个张力是整个信息架构的核心。

### 调用拆分（Splitting by Invocation）

什么时候把一个 skill 拆成两个？两个理由：
- **By invocation**：需要一个独立的 leading word 来触发，或者其他 skill 需要单独触达它。
- **By sequence**：当后续步骤的存在会诱惑 agent 在当前步骤偷懒（premature completion）时，把后续步骤藏起来。

### Leading Words

用一个已经在模型预训练中存在的紧凑概念（如 "lesson"、"red"、"tight"）来锚定行为。好处是双重的：在 body 中锚定执行（agent 每次见到这个词会触发同样的行为），在 description 中锚定调用（用户的 prompt 里的词能更可靠地触发 skill）。

### 失败模式（Failure Modes）

六个常见问题：
- **Premature completion**：步骤没做完就跳到下一步。防御：先收紧 completion criterion，不行再拆分。
- **Duplication**：同一含义出现在多个地方。
- **Sediment**：因为"加了安全、删了危险"的心态而堆积的陈旧内容。
- **Sprawl**：太长。治疗方法是信息层级：把 reference 推到外部，把分支拆分。
- **No-op**：模型默认就会做的事还写出来。测试："删掉这句话，行为会变吗？"
- **Negation**：靠禁止来引导——"不要做 X"。这会把被禁止的行为拉进 context 让它**更可用**（粉红大象效应）。"Don't think of an elephant" 之后 elephant 就是全部。治疗：**正向描述**目标行为（"写一行注释"），让被禁的那个永远不被说出口。只有实在无法正向表述的硬护栏才用禁止，且必须配正向目标。

### 写作纪律（具体方法）

- **Pruning 两步走**：先逐行检查相关性（这行还跟 skill 做什么有关吗？），再**逐句**跑 no-op 测试——一句失败就删整句，不要只删几个词。激进的删，大多数失败的 prose 应该直接删除而不是重写。
- **Description 的写法**：每个词都增加 context load，所以 description 要获得比 body 更狠的 pruning。**一个 trigger 一个分支**——同义词只是把同一个分支改名，是 duplication。
- **Co-location**：一个概念的 definition、rules、caveats 放在同一个 heading 下，而不是散落各处——这样读一个部分会把它的邻居一起带出来。

## 设计意图

这个 skill 的存在本身就是 "写 skill 需要方法论" 的宣言。它不是随意写的 prompt 集合——每个 skill 的设计决策（为什么拆？为什么放在这一层？为什么用这个词？）都有明确的词汇来描述和论证。

`GLOSSARY.md` 把黑体术语的完整定义集中在一处——这是 single source of truth 的实践。

## 依赖关系

- **依赖**：自身的 `GLOSSARY.md`（disclosed reference）
- **被依赖**：无（但它的概念被体系中每个 skill 的 design 所依赖）
- **独立可用**：是。

## 关键洞察

1. **Predictability（可预测性）是根本美德**——不是输出一样的结果，而是走一样的流程。这个区分很关键：skill 的目标不是消除模型的创造力，而是让行为路径可预期。
2. **Leading word 是这个方法论最原创的概念**。它不是一个技术机制（不是 RAG、不是 tool call），而是一个认知机制——利用预训练中已经存在的概念来节省 token 并增强一致性。这是"懂模型怎么想"的设计。
3. **No-op 测试是最实用的 pruning 工具**。大量 prompt 里充斥着"be thorough"、"pay attention"、"think carefully" 这种模型默认就会做的事——它们只占 token，不改变行为。删掉它们不是在偷懒，是在清理。
