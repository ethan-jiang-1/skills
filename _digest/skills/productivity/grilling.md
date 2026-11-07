# grilling

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/productivity/grilling/SKILL.md)

## 一句话

对整个 skills 体系的**共享面试引擎**——以逐轮（round-by-round）方式采访用户，每轮问完整个 frontier（所有前置已 settle 的决策），每题带推荐答案，直到 design tree 的每个分支都被访问过。

## 调用方式

- **model-invoked**（无 `disable-model-invocation`）
- 参数：无
- 人可输入 `/grilling`，模型也可自主触发；被 `grill-me`、`grill-with-docs`、`triage`、`wayfinder`、`improve-codebase-architecture` 等 skill 内部调用。

## 核心机制

整个 skill 定义了一套逐轮访谈协议，按 **design tree** 组织：

### Round-by-round frontier interview（逐轮边界访谈）

工作方式是**逐轮**而非一次性的：

1. **设计树**：每个决策分支出依赖它的子决策。
2. **Frontier**：当前轮次中所有前置已 settle 的决策——不需要猜测还没听到的答案就能问的问题。每轮问完整个 frontier。
3. **答案推进 frontier**：用户每轮的回答可能 settle 一些决策，推开 frontier，解锁依赖它们的新问题。
4. **收敛**：frontier 为空时结束——design tree 的每个分支都访问过，没有沉默的假设。

### 问题格式（标准化）

每轮中的每个问题有固定视觉格式，问题之间用水平分隔线隔开：

```
❓ **Q1** - **<问题标题>**: <问题正文，可能多段，含多个选项>

➡️ <推荐答案>

---

❓ **Q2** - **<问题标题>**: <问题正文，可能多段，含多个选项>

➡️ <推荐答案>
```

格式是严格规定的：❓ emoji 开头、粗体标题、正文支持多选项、推荐答案用箭头引领、同轮问题之间 `---` 分隔（2026-09 #917 新增——一轮十几问不再糊成一坨，逐题作答的边界清晰）。去掉旧的 "Recommendation" 标签。

2026-10（v1.3.2，#1193）再加一条措辞规则：**每个问题都要写成“回答 yes 就等于接受推荐答案”**。这样用户说“是”永远不会变成在否决自己的推荐项。

### Fact/Decision 分离

- **Facts 是 agent 的工作**：能从环境（文件系统、工具等）查到的事实，agent 自己去查——dispatch sub-agent、读文件、跑命令。永远不问用户"你能帮我查一下……"。
- **Decisions 是用户的工作**：每个决策单独抛给用户，等用户的回答。
- **不阻塞**：一个 running sub-agent 是 unsettled 前置，只有依赖它的下游问题需要等——不受影响的问题先问。

### 适用范围

正文覆盖任何需要逐层检验取舍的场景（description 仍以 plan/decision/idea 为触发示例）。`/grilling` 本身可以直接调用——不再必须通过 wrapper（grill-me / grill-with-docs），但两者仍然是主要入口。

## 设计意图

`grilling` 的 model-invoked 设计让它在体系中成为共享基础设施。如果它是 user-invoked，任何其他 skill 都无法内部调用它——`grill-with-docs`、`triage`、`wayfinder` 等要么各自写面试逻辑（duplication），要么放弃 interview 能力。

2026-08 的升级核心是**结构化**：从"逐层问"变成"逐轮 + frontier"——给访谈增加了一个可见的收敛结构（design tree），而不是"问到一个重要的问题就接着问"的模糊节奏。用户能看到还剩多少、树长什么样。

## 依赖关系

- **依赖**：无。完全自包含，不引用任何外部文件、URL 或脚本。
- **被依赖**：`grill-me`、`grill-with-docs`、`triage`、`wayfinder`、`improve-codebase-architecture`
- **独立可用**：是。拷出去就能用——不需要任何配套文件。

## 关键洞察

1. **Frontier 概念把"问什么"变成了数据结构问题**。不是凭感觉挑下一个问题——而是算法式的：先找出所有前置已满足的节点，这一轮通通问完。这既防止遗漏（跳过了一个已就绪的问题），也防止跳跃（问了一个前置还没定的问题）。
2. **"Fact 自己查、Decision 问用户"让 grilling 成为环境感知的访谈协议**。它不是被动等用户投喂——agent 主动探索代码库、dispatch sub-agent，同时把判断权保留给人。这也是 agent skill 与普通聊天提示的重要区别。
3. **一段极短的 prompt 能做的事比你想象的多**。整个协议正文二十余行——"round-by-round + frontier + 固定格式 + fact/decision 分离"——但在行为层面产生了一个完整、强收敛的访谈引擎。
4. **固定问题格式是人机交互的稳定性杠杆**。❓ emoji 和 ➡️ 箭头让每轮问题的视觉结构完全一致——用户不需要重新解析每轮的结构。
