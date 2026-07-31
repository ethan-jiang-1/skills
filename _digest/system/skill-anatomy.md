# SKILL.md 结构解剖

## 一句话

每个 skill 就是一个目录，里面至少有一个 `SKILL.md`（由 **frontmatter**、**description**、**body** 三部分组成），从这次上游同步开始还伴随一个 `agents/openai.yaml`（Codex 元数据）。

## Frontmatter

```yaml
---
name: skill-name           # 必须。slash command 的名字
description: ...           # 必须。人看还是模型看取决于 invocation 模式
disable-model-invocation: true  # 可选。设置了 = user-invoked，不设 = model-invoked
argument-hint: "..."       # 可选。用户传参时的提示文本
---
```

- `name`：唯一必须的字段。这是 `/skill-name` 中的名字。
- `description`：user-invoked 时是人看的（浏览 slash command 列表时展示），model-invoked 时是模型看的（每轮在 context 里）。
- `disable-model-invocation: true`：不设 = model-invoked（默认），设了 = user-invoked。对应的 Codex 层是 `agents/openai.yaml` 里的 `policy.allow_implicit_invocation: false`。
- `argument-hint`：如果 skill 接受参数（如 `handoff`、`teach`），这个文本提示用户输入什么。

## agents/openai.yaml（Codex 元数据）

每个 skill 目录现在都有这个伴随文件（详见 `invocation-model.md`）：

```yaml
interface:
  display_name: "To Tickets"
  short_description: "Split a plan into tracer-bullet tickets"
policy:
  allow_implicit_invocation: false   # 仅 user-invoked
```

- `interface.display_name` / `interface.short_description`：Codex skill picker 的 UI 元数据。
- `policy.allow_implicit_invocation`：user-invoked skill 的 Codex 层开关，与 frontmatter 的 `disable-model-invocation` 保持同步。

## Description 的写法

这是 `writing-great-skills` 的核心内容之一：

**Model-invoked 的 description：**
- 模型每轮都看到——要极其精炼
- 说明 skill 是什么 + 列出所有应当触发它的 **分支**（trigger phrases）
- 例子：`"Grill the user relentlessly about a plan or design. Use when the user wants to stress-test a plan before building, or uses any 'grill' trigger phrases."`
- 前置 skill 的 leading word——description 是它做 invocation 工作的地方

**User-invoked 的 description：**
- 只有人看到——零 context load
- 一行总结，去掉触发词列表
- 例子：`"A relentless interview to sharpen a plan or design."`

## Body 的两种类型

### Steps（步骤型）
有序的操作指令。每个步骤有 **completion criterion**——agent 能检查"我做完这一步了吗"的条件。

例子：`diagnosing-bugs`（Phase 1-6）、`triage`（Step 1-5）、`to-tickets`（Step 1-5）。

### Reference（参考型）
概念定义、规则、原则。没有步骤，agent 按需查阅。

例子：`writing-great-skills`（全是概念和规则）、`codebase-design`（全是词汇定义和原则）、`tdd`（什么是好测试、反模式、循环规则）。

### 混合型
既有步骤又有 reference。大多数 skill 是混合的。

## Body 的层级：信息层级（Information Hierarchy）

`writing-great-skills` 定义了内容应该放在哪一层的决策框架：

1. **In-skill step** — 有序步骤，在 `SKILL.md` 里。最高层，最容易被看到。
2. **In-skill reference** — 定义和规则，也在 `SKILL.md` 里。按需查阅。
3. **External reference** — 推到 `SKILL.md` 外面，在另一个文件（如 `GLOSSARY.md`、`LOGIC.md`），通过 **context pointer**（一句话引用）触达时才加载。

往下推 = progressive disclosure = 省 context，但可能藏太深。这个张力是整个信息架构的核心决策。

## Disclosed reference 模式

很多 skill 有同目录的辅助文件：

| Skill | Disclosed reference |
|---|---|
| `writing-great-skills` | `GLOSSARY.md` |
| `teach` | `MISSION-FORMAT.md`, `RESOURCES-FORMAT.md`, `LEARNING-RECORD-FORMAT.md`, `GLOSSARY-FORMAT.md` |
| `domain-modeling` | `ADR-FORMAT.md`, `CONTEXT-FORMAT.md` |
| `codebase-design` | `DEEPENING.md`, `DESIGN-IT-TWICE.md` |
| `prototype` | `LOGIC.md`, `UI.md` |
| `tdd` | `tests.md`, `mocking.md` |
| `triage` | `AGENT-BRIEF.md`, `OUT-OF-SCOPE.md` |
| `diagnosing-bugs` | `scripts/hitl-loop.template.sh` |
| `setup-matt-pocock-skills` | 5 个 seed template 文件 |

这些文件不放在 `SKILL.md` 里是因为它们只在特定分支或特定时刻需要——progressive disclosure 的实践。

## 仓库里的组织（bucket）

skill 目录分布在 `skills/` 下的六个 bucket，各自有定位：

| Bucket | 定位 | Promoted? |
|---|---|---|
| `engineering/` | 日常代码工作 | ✅ |
| `productivity/` | 日常非代码工作流 | ✅ |
| `misc/` | 保留但不推广 | ❌ |
| `personal/` | 作者自己的设置 | ❌ |
| `in-progress/` | 草稿，未 ready | ❌ |
| `deprecated/` | 已废弃 | ❌ |

只有两个 promoted bucket 进 `plugin.json`、有文档页、被 installer 展示。bucket 是**成熟度模型**——skill 从 in-progress 走向 engineering 的过程就是"毕业"。

## 人类可读的 docs 页

每个 promoted skill 还有一个**面向人的 docs 页**（`docs/<bucket>/<skill-name>.md`，发布在 `https://aihero.dev/skills-<name>`）。它不是 SKILL.md 的复制品——SKILL.md 是给 agent 执行的，docs 页是**给人记住这个 skill 存在、什么时候用它**的，用来缓解 cognitive load。约定（`.agents/writing-docs.md`）：固定骨架（Quickstart、Source 链接、What it does、When to reach for it、Where it fits）+ 可调整的中间段；**每个链接必须绝对路径**（因为发布到 aihero.dev）；add/rename/改行为时重新同步 docs 页。非 promoted bucket 没有 docs 页。

## Co-location

`writing-great-skills` 的原则：一个概念的 definition、rules、caveats 放在同一个 heading 下，而不是散落各处——读一个部分会把它的邻居一起带出来。

## 关键洞察

1. **一个 skill 的最小可行实现就是一个目录 + 一个 `SKILL.md`**。`grill-me`（1 行正文）、`grilling`（极短）、`research`（极短）都是例子。
2. **Steps vs Reference 的二分决定了 skill 的"形状"**。纯 reference skill 是平的（所有规则同级），纯 steps skill 是线性的（按顺序执行）。混合 skill 有主路径和可查阅的旁支。
3. **Disclosed reference 的数量是 skill 复杂度的诚实指标**。`setup-matt-pocock-skills` 有 5 个 reference 文件——它确实是整个体系里最复杂的 skill。
