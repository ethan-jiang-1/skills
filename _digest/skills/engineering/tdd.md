# tdd

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/tdd/SKILL.md)

## 一句话

Red → Green 循环，但有精确的约束——测试必须写在预先确认的 seam 上，每次一个垂直切片，重构属于 review 阶段而不是循环内。

## 调用方式

- **model-invoked**（无 `disable-model-invocation`，trigger：build features test-first、red-green-refactor、integration tests）
- 参数：无

## 核心机制

`tdd` 是一个 reference skill，定义了让 red-green 循环产出**值得保留的测试**的规则：

### 什么是好测试
- 通过 public interface 验证行为，不是验证实现细节
- 读起来像 specification——"user can checkout with valid cart"告诉你什么能力存在
- 不依赖内部结构——重构时不应该破坏测试

### Seam 纪律（最关键的规则）
**只测试预先确认的 seam。** 写任何测试之前，必须先写下测试的 seam 并和用户确认。不在未确认的 seam 上写测试。"你不能测试所有东西——提前同意 seam 是让测试努力集中在关键路径和复杂逻辑上的方式。"2026-10（v1.3.2，#1192）再加一条：每个候选 seam 附一行说明，写明它**能抓到什么、漏掉什么**。选择 seam 因此变成有代价对照的判断，而不是凭感觉挑一个。

### 三种反模式
1. **Implementation-coupled** — mock 内部协作者、测试 private 方法。标志：重构但行为没变时测试坏了。
2. **Tautological** — 断言用和代码相同的方式重新计算期望值（`expect(add(a, b)).toBe(a + b)`）。
3. **Horizontal slicing** — 先写全部测试、再写全部实现。这测试的是**你想象中的**行为，不是真实行为。

### 两个补充规则
- **Mock 用 SDK 风格接口**：每个外部操作建一个具体函数，而不是一个带条件逻辑的通用 fetcher。
- **测试名用领域词汇**：探索代码库时先读 `GLOSSARY.md`（如果存在），让测试名匹配项目的领域语言（来自 `GLOSSARY.md`）；模块、接口、切口等形状词汇才来自 codebase-design。

### 循环规则
- Red before green — 先写失败的测试
- One slice at a time — 一个 seam、一个测试、一个最小实现
- **Refactoring is not part of the loop** — 重构属于 `code-review` 阶段，不属于 red → green

## 设计意图

`tdd` 对经典的 "red-green-refactor" 做了一个关键的修正：**把 refactor 移出循环**。这比经典 TDD 更严格——循环只做 red-green，重构推迟到 review。这防止了 "在实现过程中过早 cleanup" 导致的循环膨胀。

Seam 纪律是另一个独特的设计：**"先同意 seam 再写测试"** 是一个结构性的 guard，防止 agent 在内部细节上过度测试。这个约束迫使 agent 在写任何测试代码之前先思考"什么是这个模块的 public interface"。

## 依赖关系

- **依赖**：自身的 `tests.md` 和 `mocking.md`（disclosed reference）；`codebase-design`（确认 seam 时调用它获取模块词汇）。读 `GLOSSARY.md` 和 ADR（soft dependency）。
- **被依赖**：`implement` 内部驱动它；`implement-spec` 的每个 implementer subagent 同样调用它
- **独立可用**：是。拷出去就能用。

## 关键洞察

1. **"Refactoring is not part of the loop" 是一个大胆的设计选择**。经典 TDD 的三个阶段被削减为两个。理由很合理：在循环中 refactor 会让 agent 分心——先只管让测试过，整洁的事留给 review。
2. **Seam 纪律解决了 agent TDD 最核心的问题：agent 会过度测试**。因为它不知道什么重要、什么不重要，它会测试一切。预先确认 seam 把这个决策权交还给用户。
3. **Tautological test 是最难检测的反模式**——agent 很容易写出 "expected value = 用同样逻辑算出来的值" 的测试。`tdd` 明确要求预期值必须来自独立来源：已知常量、手工计算的例子、spec。
