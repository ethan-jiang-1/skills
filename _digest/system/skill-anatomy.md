# SKILL.md 结构解剖

## 一句话

一个 skill 的核心是一个带 YAML frontmatter 的 `SKILL.md`：frontmatter 负责身份、发现与调用边界，Markdown body 负责执行协议。这个仓库还用 `agents/openai.yaml` 表达 Codex 元数据，并把罕见分支放进同目录 reference 文件按需加载。

## 目录结构

```text
skill-name/
├── SKILL.md
│   ├── YAML frontmatter
│   └── Markdown body
├── agents/
│   └── openai.yaml
└── optional-reference.md
```

`description` 不是与 frontmatter、body 并列的第三部分；它是 frontmatter 中的一个字段。

## SKILL.md Frontmatter

```yaml
---
name: skill-name
description: One-line identity and invocation guidance.
disable-model-invocation: true
argument-hint: "Optional argument guidance"
---
```

在这个仓库中：

- `name`：必填，定义 skill 名称。
- `description`：必填；user-invoked 时面向浏览命令的人，model-invoked 时面向负责发现 skill 的模型。**含冒号的 description 必须整体加引号**（`description: "Stop. That last message did not land: re-pitch it."`）——未加引号的冒号会破坏 YAML 解析（2026-09 #911 修复的 bug，六个 SKILL.md 中招）。
- `disable-model-invocation: true`：可选；存在时表示只有人能触发。省略时允许模型触发。
- `argument-hint`：可选；告诉人调用时可以提供什么参数。

frontmatter 回答“这是谁、谁能找到它”；body 回答“触发之后必须怎样做”。把两者混在一起，会让 invocation 文案和执行规则相互污染。

## agents/openai.yaml

这个仓库的每个 skill 都带 Codex 元数据：

```yaml
interface:
  display_name: "To Tickets"
  short_description: "Split a plan into tracer-bullet tickets"
policy:
  allow_implicit_invocation: false
```

- `interface.display_name` 和 `interface.short_description` 控制 Codex skill picker 中的展示。
- user-invoked skill 设置 `policy.allow_implicit_invocation: false`。
- model-invoked skill 省略 `policy` 块。

它与 `SKILL.md` frontmatter 表达同一个调用身份，因此两处必须同步。详见 [调用模型](./invocation-model.md)。

## Description 怎样写

### Model-invoked

description 是模型的发现索引，需要同时完成两件事：

1. 说明 skill 提供什么能力。
2. 覆盖真正不同的触发分支。

每个词都会增加持续的模型可见成本，所以同义触发词不应重复堆叠。先放能锚定行为的 leading word，再写必要的 reach 条件。

### User-invoked

description 面向浏览命令列表的人，只需一行说明“什么时候值得主动进入”。因为模型不能据此触发 skill，不需要加入 `Use when...` 触发词列表。

## Body 的两种内容

### Steps：推进状态

步骤型内容定义有顺序的行动。重要步骤应带可检查的 completion criterion，让 agent 知道何时能进入下一步。

例如：

- `diagnosing-bugs`：从建立 tight feedback loop 到修复与回归验证。
- `triage`：把原始输入逐步变成 agent-ready issue。
- `to-tickets`：把整体计划切成有 blocking edge 的 tracer-bullet tickets。

### Reference：约束判断

参考型内容定义术语、原则和规则，供执行过程按需使用。

例如：

- `writing-for-agents`：agent 文档写作的词汇和设计原则。
- `codebase-design`：deep module、interface、seam 和 locality。
- `tdd`：测试质量、mocking 边界和 red-green-refactor 纪律。

大多数 skill 是混合型：steps 提供主路径，reference 约束路径中的判断。

## 三层信息层级

内容应该放多近，取决于 agent 在执行时多快需要它：

1. **In-skill step**：有序流程，skill 一触发就需要。
2. **In-skill reference**：正文中的定义和规则，在执行中反复需要。
3. **Pointer 后的 reference**：只在特定分支通过 context pointer 加载。它可以是同目录、仍属于该 skill 的 disclosed reference，也可以是 skill 系统外的 external reference。

```text
model-invoked description   持续参与发现
        ↓ skill 被触发
SKILL.md body               执行时加载
        ↓ 命中特定分支
disclosed / external ref    按需加载
```

内容往下放首先保护主路径的信息层级，也能减少无关 context；代价是更难被及时发现。context pointer 因而不能只是裸链接；它要说明何时读取，以及读取它是为了完成什么判断。

## Disclosed Reference 示例

| Skill | 按需加载的材料 |
|---|---|
| `writing-for-agents` | `SKILL-MECHANICS.md` |
| `teach` | `MISSION-FORMAT.md`、`RESOURCES-FORMAT.md`、`LEARNING-RECORD-FORMAT.md`（目录里的 `GLOSSARY-FORMAT.md` 当前无 pointer） |
| `domain-modeling` | `ADR-FORMAT.md`、`GLOSSARY-FORMAT.md` |
| `codebase-design` | `DEEPENING.md`、`DESIGN-IT-TWICE.md` |
| `prototype` | `LOGIC.md`、`UI.md` |
| `tdd` | `tests.md`、`mocking.md` |
| `triage` | `AGENT-BRIEF.md`、`OUT-OF-SCOPE.md` |
| `diagnosing-bugs` | `scripts/hitl-loop.template.sh` |
| `setup-matt-pocock-skills` | 项目配置的 seed templates |

reference 文件数量能提示一个 skill 有多少按需分支或模板，但不是绝对复杂度指标。复杂度还可能藏在状态转换、外部系统和依赖图中。

## Bucket 是多轴分类

五个 bucket 不是一条从低到高的成熟度阶梯。它们把三个维度压在一层目录中：

| Bucket | 主要表达的维度 | 含义 | Promoted? |
|---|---|---|---|
| `engineering/` | 工作领域 + 发布状态 | 日常代码工作，已推广 | 是 |
| `productivity/` | 工作领域 + 发布状态 | 日常非代码流程，已推广 | 是 |
| `misc/` | 推广范围 | 保留但不推广 | 否 |
| `in-progress/` | 生命周期 | 尚未准备发布的草稿 | 否 |
| `deprecated/` | 生命周期 | 已退出使用 | 否 |

一个 skill 从 `in-progress/` 移到 `engineering/` 或 `productivity/`，同时发生两件事：生命周期从草稿变为 promoted，并被归入工作领域。反过来，`engineering/` 与 `productivity/` 彼此不是成熟度高低关系。`personal/` bucket 已在 2026-08 被删除——它的 skill 要么废弃、要么不再维护。

promoted skill 会进入 top-level README、Claude Code plugin manifest 和 human-facing docs；其余 bucket 不进入这些发布面。

## 人类可读的 Docs 页

每个 promoted skill 还有 `docs/<bucket>/<skill-name>.md`，发布 URL 统一为 `https://aihero.dev/skills-<skill-name>`。

它与 `SKILL.md` 面向不同消费者：

- `SKILL.md` 让 agent 稳定执行协议。
- docs 页让人记住 skill 的用途、进入时机和系统位置。
- `_digest` 进一步解释跨 skill 的结构与设计理由。

这三层不应相互复制；它们分别承担执行、发现和系统理解。

## Co-location

同一个概念的 definition、rules 和 caveats 应放在同一 heading 下。这样 agent 加载一个概念时，会同时得到约束它的邻近信息，也减少规则散落后互相漂移。

## 关键洞察

1. **一个通用 skill 的最小核心是目录与 `SKILL.md`；这个仓库还要求 Codex 元数据。**
2. **frontmatter 管可达性，body 管行为，reference 管按需深度。** 三者对应不同加载时机。
3. **Steps 与 reference 是内容类型，调用身份是访问控制。** 不要把这两个维度混为一谈。
4. **目录 bucket 同时编码领域、推广范围和生命周期。** 阅读结构时要主动拆开这几个维度。
