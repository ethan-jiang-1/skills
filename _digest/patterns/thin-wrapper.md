# Thin Wrapper 模式

## 是什么

一个 user-invoked skill 用极薄的正文，把执行委托给一个或多个 model-invoked skill。wrapper 提供面向人的命令名称和描述，engine 保留可被模型与其他 skill 触发的共享协议。

`grill-me` 只委托给 `grilling`；`grill-with-docs` 同时组合 `grilling` 与 `domain-modeling`。两者都不复制底层访谈或领域建模规则。

## 典型实例

```text
grill-me
  user-invoked wrapper
  "Call the Skill tool with \"grilling\"."
        │
        ▼
grilling
  model-invoked engine
  共享访谈协议
```

人也可以直接输入 `/grilling`。wrapper 的价值不是阻止直接调用，也不是消除 engine 已经承担的 context load；它是在不新增模型可见 description 的前提下，提供一个更适合人的入口，并把行为继续留在单一来源中。2026-09 #878 起，wrapper 的委托语句统一写显式的 Skill tool 调用（`grill-with-docs` 的一行正文是 `Call the Skill tool twice, for "grilling" and "domain-modeling".`），而不是 `/skill`-style 散文——命中更可靠，也更跨 harness。

## 为什么需要这个模式

调用模型带来三个约束：

1. 共享 engine 必须 model-invoked，其他 skill 才能触达它。
2. model-invoked description 面向模型发现，并持续占用模型的 skill 索引。
3. user-invoked wrapper 的 description 只面向人；其 body 只在人显式调用后加载。

因此，当共享协议还需要一个不同名称、不同说明或不同组合方式的人类入口时，thin wrapper 能把 **入口 UX** 与 **执行所有权** 分开。

它不会减少 engine 本身的 context load。它避免的是另一种成本：为了人类入口复制一份执行逻辑，或者再增加一个 model-invoked description。

## 什么时候值得用

同时满足以下条件时再加 wrapper：

- 已有 model-invoked engine 确实需要自主可达或跨 skill 复用。
- 人类入口需要更清楚的名称、说明，或需要组合多个 engine。
- wrapper 可以保持足够薄，不成为第二份规则来源。

如果人直接调用 engine 已经清楚，或者逻辑根本不需要被其他 skill 触发，就不必为了形式创建 wrapper。

## 和 Router 的区别

| | Thin wrapper | Router |
|---|---|---|
| **作用** | 进入一套已确定的执行协议 | 在多条 flow 之间帮助人选择 |
| **结果** | 立即委托给 engine | 建议人下一步输入哪个命令 |
| **典型关系** | 一对一或少量固定组合 | 一对多情境映射 |
| **例子** | `grill-me` | `ask-matt` |

两者都可以 user-invoked，因此自身 description 不常驻模型索引；区别在于 wrapper 执行固定委托，router 保留人的路径选择权。

## 关键洞察

1. **可复用性来自 engine 的可达性，不来自 wrapper。** engine 必须 model-invoked，wrapper 只改善人类入口。
2. **“薄”保护 single source of truth。** wrapper 一旦开始重写 engine 的规则，二者就会漂移。
3. **wrapper 是有条件的 UX 层，不是必选结构。** 它必须用更清楚的入口或有价值的组合来证明新增 cognitive load 值得。
