# codebase-design

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/codebase-design/SKILL.md)

## 一句话

定义了一套精确的**深模块设计词汇**（module、interface、depth、seam、adapter、leverage、locality），让 agent 在架构设计时有统一的操作性语言。

## 调用方式

- **model-invoked**（无 `disable-model-invocation`，trigger：设计模块接口、找 deepening 机会、决定 seam 放哪、让代码更可测试）
- 参数：无

## 核心机制

这是一个纯 reference skill——全是概念定义和原则，没有步骤。核心概念：

| 术语 | 定义 | 避免说 |
|---|---|---|
| **Module** | 任何有接口和实现的东西（函数、类、包、跨层切片），故意 scale-agnostic | unit、component、service |
| **Interface** | 调用者需要知道的一切：类型签名 + 不变量 + 排序约束 + 错误模式 + 必需配置 + 性能特征 | API、signature（太窄） |
| **Implementation** | 模块内部的东西——它的代码主体。与 Adapter 区分（Adapter 是接口的满足者，Implementation 是模块自身的内部） | — |
| **Depth** | 接口后隐藏的行为量 / 接口复杂度。深模块 = 小接口 + 大实现 | — |
| **Seam** | 可以不编辑那个地方就能改变行为的位置（Feathers） | boundary（DDD 重载） |
| **Adapter** | 在 seam 处满足接口的具体东西。描述角色而非实质 | — |
| **Leverage** | 调用者从 depth 中得到的好处：单位接口学习成本换更多能力 | — |
| **Locality** | 维护者从 depth 中得到的好处：修改、bug、知识集中在模块内 | — |

词汇之间的**关系**（SKILL.md 有专门的 Relationships 节）：
- 一个 **Module** 恰好有一个 **Interface**（呈现给调用者和测试的表面）
- **Depth** 是 **Module** 相对于其 **Interface** 的属性
- **Seam** 是 **Module** 的 **Interface** 所在的位置
- **Adapter** 坐在 **Seam** 处满足 **Interface**
- **Depth** 给调用者带来 **Leverage**，给维护者带来 **Locality**

核心原则：
- **Depth is a property of the interface, not the implementation.**
- **The deletion test**：删除这个模块，复杂度是集中还是转移？
- **The interface is the test surface.** 调用者和测试跨越同一个 seam。
- **One adapter means a hypothetical seam. Two adapters means a real one.** 不要为不会变化的东西引入 seam。

**Deep vs shallow 的判断**（设计接口时问三个问题）：
- 能减少方法的数量吗？
- 能简化参数吗？
- 能在内部藏更多复杂度吗？

**Designing for testability**（好接口让测试自然）：
1. **接受依赖，不要创建依赖**——把 `paymentGateway` 传进来，而不是在函数内部 `new StripeGateway()`
2. **返回结果，不要制造副作用**——`calculateDiscount(cart): Discount` 比 `applyDiscount(cart): void`（改 cart）好测
3. **小表面积**——方法越少要测的越少，参数越简单测试设置越简单

**怎么实际 deepen（DEEPENING.md 的操作核心）：** 按依赖类型分类，每类有对应的测试策略：
1. **In-process**（merge、直接通过接口测试）——直接深化，无碍
2. **Local-substitutable**（有 stand-in 可替换）——可深化
3. **Ports & adapters**（port + 真实/测试 adapter）——在 seam 处深化
4. **True external / mock**（注入的 port + mock adapter）——用 mock 在边界测试

以及 **"replace, don't layer"**：浅模块的旧单元测试在深化后的模块接口测试存在后就成了 waste——**删掉旧测试，在深化的模块接口处写新测试**。接口就是测试面。

## 设计意图

这个 skill 的存在本身就是 "agent 也需要词汇" 的宣言。没有精确的词汇，agent 在讨论架构时会滑向模糊的词（component、service、layer），而模糊的词导致模糊的决策。

最值得注意的是 **Rejected framings** 部分——明确记录了考虑过但故意拒绝的设计：
- 拒绝 Ousterhout 的 depth-as-ratio-of-lines（因为会奖励 padding 实现）
- 拒绝 "interface" = TypeScript 的 `interface` 关键字（太窄）
- 拒绝 "boundary"（因为 DDD 的 bounded context 已经占用了）

## 依赖关系

- **依赖**：自身的 `DEEPENING.md` 和 `DESIGN-IT-TWICE.md`（disclosed reference）
- **被依赖**：`tdd`、`improve-codebase-architecture` 都使用它的词汇
- **独立可用**：是。拷出去就能用。

## 关键洞察

1. **"Rejected framings" section 是最诚实的设计文档**。它告诉你 not just what we chose, but what we explicitly decided against and why。这是工程师之间传递设计意图的方式。
2. **词汇的选择不是中立的**。"module" 故意 scale-agnostic——一个函数和一个包都可以是 module。这个选择让深模块的思维既适用于微观设计（单个函数签名）也适用于宏观设计（服务边界）。
3. **DESIGN-IT-TWICE.md 是一个 meta-pattern**：用 parallel sub-agent 同时探索多个接口设计，然后比较。这是利用 agent 的并行能力来做设计探索——人类设计师很难做到真正独立的多个方案，但并行 agent 可以。
