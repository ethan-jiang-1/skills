# grill-me

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/productivity/grill-me/SKILL.md)

## 一句话

对计划或设计进行 relentless（不留情面的）面试，逐层走完决策树的每一个分支。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：无
- 人输入 `/grill-me` 触发

## 核心机制

整个 `SKILL.md` 只有一行正文：

```
Call the Skill tool with "grilling".
```

这就是全部。`grill-me` 本身没有任何逻辑——它是一个**薄包装（thin wrapper）**，唯一的职责是给人一个可以输入的 slash command 名字，然后把所有工作委托给 model-invoked 的 `grilling`。2026-09 #878 之前这一行写的是 `Run a /grilling session.`；改成显式的 Skill tool 调用是为了让委托更可靠地发生。

## 设计意图

用户可以直接输入 `/grilling`；`grill-me` 的价值不是消除 `grilling` 已经承担的 context load，而是把人类入口与共享引擎解耦。`grilling` 的 description 为模型发现而写，`grill-me` 则提供一个面向人的名称和说明。

`grill-me` 把这个关系翻转过来：
- `grill-me`（user-invoked）→ description 不常驻模型索引，人记住这个名字
- `grilling`（model-invoked）→ 付出 context load，但换来了被其他 skill（`grill-with-docs`、`triage`、`wayfinder`、`improve-codebase-architecture`）复用的能力

这是一个**关注点分离**：入口（给人用的）和引擎（给模型和其他 skill 用的）分开。

## 依赖关系

- **依赖**：`grilling`（硬依赖——没有它 grill-me 什么也做不了）
- **被依赖**：无（user-invoked skill 不能被其他 skill 调用）
- **独立可用**：不能——必须和 `grilling` 一起安装

## 关键洞察

1. **薄包装不是偷懒，是刻意设计**。一行正文的 `SKILL.md`（`Call the Skill tool with "grilling".`）提供了不新增模型可见 description 的人类入口，同时让 `grilling` 保持可复用，并让两者各自使用适合受众的描述。
2. **这是整个体系里最干净的 "wrapper-over-primitive" 实例**。理解了这个模式，就理解了 `writing-for-agents` 的 `SKILL-MECHANICS.md` 里 "Splitting by invocation" 的核心思想。
3. **grill-me 不是唯一的 wrapper**。`grill-with-docs`（engineering/）也是 `grilling` 的 wrapper——同样的面试引擎，加上写 ADR 和 glossary 的状态化输出。`grilling` 是共享引擎，多个 wrapper 各自给它不同的入口和输出格式。
