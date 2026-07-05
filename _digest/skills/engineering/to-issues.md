# to-issues

## 一句话

把 PRD（或任何计划）拆成**垂直切片**的 issue 列表，每个 slice 穿过所有层（schema → API → UI → tests），独立可交付。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：可选（可以传 issue 引用或路径）
- 硬依赖 `setup-matt-pocock-skills`

## 核心机制

`to-issues` 的核心概念是 **tracer bullet（曳光弹）**：每个 issue 是一个薄的垂直切片，贯穿所有集成层。

```
❌ 水平切片（不做）：
  Issue 1: 数据库 schema
  Issue 2: API 层
  Issue 3: UI 层

✅ 垂直切片（做这个）：
  Issue 1: 用户注册全链路（schema → API → UI → tests）
  Issue 2: 用户登录全链路（schema → API → UI → tests）
  Issue 3: 密码重置全链路（...）
```

每个 issue 的模板包含：做什么、验收标准、被谁阻塞。issue 按依赖顺序发布（blocker 先发），这样后续 issue 可以引用真实的 issue ID。

发布前先让用户审查切片的粒度和依赖关系。

## 设计意图

垂直切片的哲学来自软件交付的最佳实践：一个水平切片（所有数据层、所有 API 层）在任何一层完成之前都没法 demo，而一个垂直切片完成就能跑通。Agent 也适用同样的逻辑——每个 issue 是一个 agent 可以独立拿起来、独立完成、独立验证的工作单元。

关键设计：
- **先 prefactor**——"Make the change easy, then make the easy change。"在拆 issue 之前，先看有没有重构能让后续实现更简单。
- **按依赖顺序发布**——blocker 先发，这样后续 issue 的 "Blocked by" 字段能引用真实 ID。
- **issue 描述不写具体文件路径和代码**——因为它们会过时。只有 prototype 产出的关键决策片段（state machine、schema）可以内联。

## 依赖关系

- **依赖**：`setup-matt-pocock-skills`（硬依赖——需要知道 issue tracker 和标签）
- **被依赖**：产出的 issue 被 `implement` 消费
- **独立可用**：需要先跑 setup

## 关键洞察

1. **垂直 vs 水平切片是最核心的概念**。这也是最容易出错的地方——model 倾向于按层拆分（"先做数据库，再做 API"），但这个 skill 明确禁止。垂直切片意味着每个 issue 都是一个可独立 demo 的完整功能。
2. **"Make the change easy, then make the easy change"是 Kent Beck 的名言**，被编码进了流程。Prefactor 不是可选项——它是第一步。
3. **issue 的独立性和 agent 的 context 管理是对应的**。每个 issue 在独立的 context window 中实现——这是 `ask-matt` 主流程的 key insight：issue 越独立，agent 越不容易在跨 issue 的上下文里迷失。
