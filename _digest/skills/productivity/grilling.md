# grilling

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/productivity/grilling/SKILL.md)

## 一句话

对整个 skills 体系的**共享面试引擎**——对用户的计划、决策或想法进行 relentless（不留情面的）逐层追问，每次一个问题，附带推荐答案，直到达成共识。

## 调用方式

- **model-invoked**（无 `disable-model-invocation`）
- 参数：无
- 人可输入 `/grilling`，模型也可自主触发；被 `grill-me`、`grill-with-docs`、`triage`、`improve-codebase-architecture` 等 skill 内部调用

## 核心机制

整个 skill 就是一段极短的 prompt，定义了面试协议：

1. **逐层走决策树**：按依赖顺序提问——先解决父决策，再进入子分支。不是随机跳跃。
2. **一次一个问题**：明确禁止一次问多个，"bewildering"（让人困惑）。
3. **每题带推荐答案**：不让用户面对空白——而是对一个提案做出反应。这是降低认知负荷的关键设计。
4. **fact 自己查，decision 问用户**：如果某个**事实**能从环境（文件系统、工具等）查到，就去查而不是问。但**决策**是用户的——每个决策都单独抛给用户，等用户的答案。
5. **不执行**：直到用户确认达成共识，不采取任何行动。

## 设计意图

`grilling` 是 model-invoked 的——这意味着它的 description（`Grill the user relentlessly about a plan, decision, or idea...`）在每轮对话的 context 里。这个 cost 之所以值得，是因为**多个 skill 需要内部调用它**：

- `grill-me`：给人用的纯入口
- `grill-with-docs`：面试 + 写 ADR 和 glossary
- `triage`：issue 分类时用它面试用户
- `improve-codebase-architecture`：架构扫描后用它验证发现

如果 `grilling` 是 user-invoked，上述任何一个 skill 都无法调用它（user-invoked skill 不能被其他 skill 触达）。

## 依赖关系

- **依赖**：无。完全自包含，不引用任何外部文件、URL 或脚本。
- **被依赖**：`grill-me`、`grill-with-docs`、`triage`、`improve-codebase-architecture`
- **独立可用**：是。拷出去就能用——不需要任何配套文件。

## 关键洞察

1. **一段极短的 prompt 能做的事比你想象的多**。"一次一个问题 + 每题带答案 + fact 自己查、decision 问用户"——这三条规则产生的行为远比文字本身丰富。好的 skill 不在于篇幅，在于规则之间的互动。
2. **它是整个体系中被复用最多的 skill 之一**。model-invoked 的设计让它成为了共享基础设施。如果没有 invocation 模型的二分法，要么每个 skill 都得自己写面试逻辑（duplication），要么就得把面试逻辑硬编码进某个 user-invoked skill（无法复用）。
3. **"fact 自己查、decision 问用户"让 `grilling` 成为环境感知的访谈协议**。它主动探索代码库来减少对用户的打扰，同时把真正的判断权保留给人。这也是 agent skill 与普通聊天提示的重要区别。
4. **它服务 plan、decision 和 idea 三类对象**。只要问题需要逐层检验人的取舍，都可以复用同一个访谈引擎；`wayfinder` 的默认 grilling ticket 就建立在这层能力上。
