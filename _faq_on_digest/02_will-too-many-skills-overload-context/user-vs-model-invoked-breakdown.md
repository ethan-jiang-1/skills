# 这套 skill 的调用身份如何划分？

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [调用模型](../../_digest/system/invocation-model.md)

调用身份是访问控制，不是重要性排名。两类 skill 都可以由人直接使用；差别在于模型和其他 skill 能不能到达它。

| 身份 | 谁能触发 | description 的主要受众 | 持续模型可见成本 |
| --- | --- | --- | --- |
| user-invoked | 人 | 浏览命令或 picker 的人 | 不进入模型的常驻可达索引 |
| model-invoked | 人或模型 | 判断是否该调用的模型 | description 参与 skill 发现 |

在源码中，Claude Code 的 `SKILL.md` frontmatter 用 `disable-model-invocation: true` 标出 user-invoked；Codex 的 `agents/openai.yaml` 用 `policy.allow_implicit_invocation: false` 表达同一限制。两个文件必须保持一致。

## 当前 promoted 集合的分组

**user-invoked 人类入口：**

`ask-matt`、`grill-with-docs`、`triage`、`improve-codebase-architecture`、`setup-matt-pocock-skills`、`to-spec`、`to-tickets`、`implement`、`implement-spec`、`wayfinder`、`retro`、`grill-me`、`handoff`、`teach`、`to-questionnaire`、`wait-what`。

**model-invoked 可复用协议：**

`prototype`、`diagnosing-bugs`、`research`、`tdd`、`domain-modeling`、`codebase-design`、`code-review`、`pr`、`grilling`、`wizard`、`writing-for-agents`。

这份清单是 2026-09（v1.3.1，promoted 共 27 个）的快照；要确认当前状态，应以各目录的 [`SKILL.md`](../../skills/engineering/ask-matt/SKILL.md) 与 `agents/openai.yaml` 为准。

## 读懂“零 context load”

“user-invoked 是零 context load”只是缩写：它指该 skill 的 description 不承担持续的模型发现成本。人一旦显式调用它，正文仍要加载并执行。反过来，model-invoked 只让模型多一个可发现的候选，不免除人对结果与建议的判断责任。

可达性规则是：人可以进入两类 skill；user-invoked 入口可以调用 model-invoked 协议；任何 skill 都不能代替人触发另一个 user-invoked 入口。完整解释见 [调用模型](../../_digest/system/invocation-model.md)。
