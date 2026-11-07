# diagnosing-bugs

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/diagnosing-bugs/SKILL.md)

## 一句话

一个针对**难 bug** 的六阶段诊断流程——核心思想是：**先建一个 tight feedback loop，再谈别的。**

## 调用方式

- **model-invoked**（无 `disable-model-invocation`，触发词：diagnose、debug this、something broken/throwing/failing/slow）
- 参数：无

## 核心机制

六个阶段（前置 Redact 步骤 + 六个诊断阶段），Phase 1 是整个 skill 的灵魂：

**前置 — Redact secrets**

在开始任何诊断之前，先识别并脱敏日志、错误输出、配置文件中可能泄露的 API key、token、密码等——避免敏感信息进入 context 持久化存储。

**Phase 1 — Build a feedback loop（这是核心）**

> "This is the skill. Everything else is mechanical."

在开始看代码、提假设之前，必须先建一个**tight feedback loop**——一个能对本 bug 变红、修复后变绿的 pass/fail 信号。提供了 10 种建造方法（按优先级排列）：

1. Failing test
2. Curl/HTTP script
3. CLI invocation + fixture
4. Headless browser script
5. Replay a captured trace
6. Throwaway harness
7. Property/fuzz loop
8. Bisection harness
9. Differential loop
10. HITL bash script（最后手段——人在回路但结构化）

有了 loop 之后，还要**tighten**：更快、信号更锐利、更确定性。30 秒的 flaky loop 和不存在的差不多；2 秒的确定性 loop 是调试超能力。

**后续阶段**（有了 loop 之后才进入）：
- Phase 2: Reproduce + minimise（缩到最小复现）
- Phase 3: Hypothesise（3-5 个可证伪假设，排序，给用户看）
- Phase 4: Instrument（一次只改一个变量，debug log 打 tag）。**Perf branch**：性能回归时日志通常误导——直接建 baseline 测量（timing harness、performance.now()、profiler、query plan），然后 bisect。**先测后修**，不是先打日志。
- Phase 5: Fix + regression test（在正确的 seam 上写回归测试）。如果这个 red 是**强制变异**造出来的，先和原始副本 `diff`，证明变异真的落地，再相信这个失败
- Phase 6: Cleanup（删 debug log、扔 prototype、在 commit message 里记录正确假设）

## 设计意图

这个 skill 解决的是人类（和 AI）在调试时最常犯的错误：**直接跳到假设阶段**。Phase 1 的绝对主义——"如果你发现自己在建好 loop 之前就开始读代码构建理论，停下来"——是故意这么强硬的。

几个关键设计选择：
- **不建 loop 就不准往前走**。Phase 1 有正式的完成标准 checklist（red-capable、deterministic、fast、agent-runnable）。
- **假设必须是可证伪的**。格式："如果 X 是原因，那么改变 Y 会让 bug 消失 / 改变 Z 会让它更糟。"不能表述预测的假设是 vibe——丢弃或 sharpen。
- **红必须是真的红**。2026-10（#1209）补的那句 diff 检查，针对的是一类很隐蔽的假阳性：你以为自己改坏了代码，实际上编辑没生效或改错了文件，于是测试的失败来自别的原因。先证明变异落地，再让它充当证据。

> 历史：Phase 6 原为 "Cleanup + post-mortem"——修复后追问"什么能预防这个 bug"，架构类答案 hand off 给 `improve-codebase-architecture`。2026-09（#880）删除了这段 hand-off：它的实现方式是 Skill tool 调用一个 user-invoked skill（机制上不可达），且发生在无人值守的修 bug 流程里，实践中极少触发。删比软化好。"这个 bug 是否暴露了架构问题"的思考仍然成立，只是不再有自动的 hand-off 动作。

## 依赖关系

- **依赖**：无硬依赖。读 `GLOSSARY.md` 和 ADR 是 soft dependency。HITL 模式依赖同目录 `scripts/` 下的 `hitl-loop.template.sh`。
- **被依赖**：无（没有其他 skill 调用它）。
- **独立可用**：是。拷出去就能用。

## 关键洞察

1. **"This is the skill. Everything else is mechanical."** 这句话是整个 skill 的哲学。建 loop 是难的、创造性的部分；二分搜索、假设验证是机械的。把 90% 的精力花在 Phase 1。
2. **Redact first** 是 2026-08 新增的安全层——再好的 loop 也不值得把 API key 泄露到 context 里。诊断和安全的顺序不可颠倒。
3. **10 种 loop 建造方法是按可自动化程度排序的**。failing test 最好（全自动），HITL 最差（需要人操作）。但即使 HITL 也被结构化了——`hitl-loop.template.sh` 用 KEY=VALUE 来捕获人的操作结果。
4. **被删掉的 post-mortem hand-off 是一个跨 skill 调用规则的教训**。"没有好 seam 的 bug 是架构问题"这个判断本身有价值，但把它的 follow-through 写成对 user-invoked skill 的自动调用，在机制上就是死路（见 [调用模型](../../system/invocation-model.md)）。真正需要架构改进时，由人决定进入 `/improve-codebase-architecture`。
