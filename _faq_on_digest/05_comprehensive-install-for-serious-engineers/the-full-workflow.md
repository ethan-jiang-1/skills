# 补充：完整工作流全景

装完这 20 个 skill 之后，你拥有的是这样一条流水线：

```
                    /setup-matt-pocock-skills（只跑一次）
                              │
              ┌───────────────┼───────────────┐
              ▼               ▼               ▼
         外部 bug/PR      新 idea          东西坏了
              │               │               │
              ▼               ▼               ▼
          /triage        /grill-with-docs  /diagnosing-bugs
         （分类验证）     （面试+建领域模型） （tight loop→修）
              │               │               │
              │       ┌───────┴───────┐       │
              │       ▼               ▼       │
              │   /to-spec         /handoff   │
              │   （对话→spec）      /prototype │
              │       │           （可选旁路）  │
              │       ▼               │       │
              │   /to-tickets         │       │
              │   （拆垂直切片tickets）│       │
              │       │               │       │
              └───────┴───────────────┘       │
                          │                   │
                          ▼                   │
                      /implement              │
                 （TDD→code-review→commit）    │
                          │                   │
                          ▼                   ▼
                    代码合入，循环结束

   大型迷雾工作（一个 session 装不下）
              │
              ▼
         /wayfinder（画决策地图，一次解决一个 ticket）
              │
              ▼
         map 清晰 → hand off 回 /to-spec → 汇入主流程
```

## 三条路径

1. **主路径（idea → ship）**：`grill-with-docs` → `to-spec` → `to-tickets` → `implement`。大部分新功能走这条路。
2. **匝道 A（外部输入）**：`triage` → agent-ready ticket → `implement`。处理别人报的 bug 或 feature request。
3. **匝道 B（紧急修复）**：`diagnosing-bugs` → tight loop → fix。修好之后如果根因是架构问题，hand off 给 `improve-codebase-architecture`。

## 大型工作导航（wayfinder）

绿场项目或大到装不下一个 session 的功能：先 `/wayfinder` 把工作画成一张 decision ticket 地图（一次一个 session 解决一个 ticket），map 清晰后 hand off 回主流程的 `/to-spec`。wayfinder 产的是 decisions 不是 deliverables——真正构建走主流程。

## 旁路和循环

- **prototype 旁路**：主流程中碰到需要跑起来才能回答的问题，`/handoff` 出去 → `/prototype` → `/handoff` 回来。
- **架构改进循环**：`improve-codebase-architecture` 扫描 → 产生 idea → 进入主流程的 `grill-with-docs`。形成"改进→面试→构建"的正反馈。

## 词汇层总在底下

`domain-modeling` 和 `codebase-design` 被多个 skill 内部调用——你不是直接输入它们，而是其他 skill（`grill-with-docs`、`improve-codebase-architecture`）在运行中驱动它们。它们维护的是所有 skill 共享的领域知识和设计词汇。
