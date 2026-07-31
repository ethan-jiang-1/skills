# 补充：和 04 方案的区别

| | 04（日常最小集） | 05（全量工程方案） |
|---|---|---|
| **skill 数** | 7 个 | 20 个 |
| **适用场景** | 日常编码、修 bug、面谈想法 | 完整软件开发流程 |
| **主流程** | 无（只有 `implement` 执行端） | 完整：grill → spec → tickets → implement |
| **issue 管理** | 无 | `triage` + `to-tickets` + `to-spec` |
| **代码健康** | 无 | `improve-codebase-architecture` + `codebase-design` |
| **context 开销** | ~300 tokens（3 个 model-invoked） | ~900 tokens（9 个 model-invoked） |

## 怎么选

- 你是**独立开发者**，一个人写代码，没有 issue tracker，不需要 spec→tickets 流程 → **04 就够了**。核心循环：grill → implement → diagnose → repeat。
- 你是**团队工程师**，有 issue tracker，功能需要 spec、需要拆 tickets、需要 review → **用 05**。完整的 idea→ship 流水线。
- 你**不确定** → 从 04 开始，碰到需要 `to-spec` 或 `triage` 的场景时 `ask-matt` 会告诉你，当场加上就是。04 和 05 之间没有鸿沟——04 是 05 的子集。
