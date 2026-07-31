# Thin Wrapper 模式

## 是什么

一个 user-invoked skill（薄包装）只做一件事：把调用委托给一个（或多个）model-invoked skill（执行引擎）。包装本身没有逻辑。`grill-me` 委托给一个引擎（`grilling`）；`grill-with-docs` 委托给两个（`grilling` + `domain-modeling`）——模式相同，只是引擎数不同。

## 典型实例

`grill-me` → `grilling`：

```
grill-me (user-invoked, 1行正文)
  └── "Run a /grilling session."

grilling (model-invoked, 7行)
  └── 实际的面试协议
```

`grill-with-docs`（engineering/）也是 `grilling` 的另一个 wrapper——同样的引擎，加了写 ADR 和 glossary 的输出。

## 为什么需要这个模式

根源在于 invocation 模型的二分法：

1. **Model-invoked skill 可以被其他 skill 调用，但付出 context load。**
2. **User-invoked skill 零 context load，但不能被其他 skill 调用。**

如果一个逻辑需要同时满足"给人零 cost 入口"和"被其他 skill 复用"，就必须拆成两个 skill：一个 user-invoked wrapper（给人用），一个 model-invoked engine（给其他 skill 用）。

`grilling` 是共享引擎——`grill-me`、`grill-with-docs`、`triage`、`improve-codebase-architecture` 都调它。如果 `grilling` 是 user-invoked，这些 skill 全都无法触达它。

## 怎么识别

- 一个 user-invoked skill 的 body 只有一行 "/xxx" 委托
- 被委托的 skill 是 model-invoked
- 被委托的 skill 被多个其他 skill 引用

## 和 router skill 的区别

- **Thin wrapper**：1 对 1 委托。入口 = 引擎的别名。
- **Router skill**（如 `ask-matt`）：1 对多映射。入口 = 导航，告诉你去哪个 skill。

两者都是 user-invoked，都零 context load，但 thin wrapper 直接执行，router 只是指路。

## 关键洞察

1. **这个模式是 invocation 二分法的必然产物**。不是设计者"喜欢拆"，而是类型系统（user-invoked 不能调 user-invoked）强迫引擎必须是 model-invoked，那给人用的入口就只能是 wrapper。
2. **薄包装的"薄"是美德**。如果 wrapper 里有逻辑，就产生了 duplication——引擎改了你还要改 wrapper。一行正文的 `grill-me` 是最理想的状态。
3. **判断要不要拆出 wrapper 的标准**：这个逻辑是否同时需要 (a) 被其他 skill 调用 和 (b) 给人一个零 cost 入口？两个都是 true 才拆。只有一个 true 就不需要——要么直接 model-invoked（不要 wrapper），要么直接 user-invoked（不要 engine）。
