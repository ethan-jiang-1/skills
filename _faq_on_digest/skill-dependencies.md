# Q: skill 之间有依赖吗？装一个必须装另一个吗？

**大部分 skill 是独立的，拷走就能用。但有几种依赖关系需要注意。**

## 硬依赖（不装就跑不了）

这些 skill 依赖 `setup-matt-pocock-skills` 产出的配置文件。没有 `docs/agents/issue-tracker.md` 等文件，它们不知道 issue 在哪、label 叫什么：

| Skill | 缺了什么后果 |
|---|---|
| `triage` | 不知道 issue tracker 在哪、label 叫什么 |
| `to-issues` | 不知道往哪发布 issue |
| `to-prd` | 同上 |
| `code-review` | 不知道从哪 fetch issue |

如果只装这些不装 `setup-matt-pocock-skills`，它们会在运行时提示你 "run `/setup-matt-pocock-skills` first"。

## 调用依赖（wrapper → engine）

Thin wrapper 把工作委托给 model-invoked engine。装 wrapper 必须装 engine：

| Wrapper | 需要的 Engine |
|---|---|
| `grill-me` | `grilling` |
| `grill-with-docs` | `grilling` + `domain-modeling` |
| `implement` | `tdd` + `code-review` |

反过来不需要——你可以只装 `grilling` 不装 `grill-me`（直接 `/grilling` 也能用）。

## 编排依赖（orchestrator 调多个 skill）

`improve-codebase-architecture` 内部调用 `codebase-design` + `grilling` + `domain-modeling`。只装它不装这三个的话，走到对应阶段会失败。

## 完全独立的 skill（零依赖，拷走即用）

这些 skill 不依赖任何其他 skill：

`grilling`、`handoff`、`teach`、`writing-great-skills`、`diagnosing-bugs`、`domain-modeling`、`codebase-design`、`prototype`、`research`、`tdd`、`resolving-merge-conflicts`、`ask-matt`

其中 `ask-matt` 比较特殊——它本身不依赖其他 skill，但它引用的 skill 不存在的话，它就是一张指向不存在目的地的地图。

## 快速参考：最小安装集

| 你想做什么 | 最少装哪些 |
|---|---|
| 面试一个想法 | `grilling`（或 `grill-me` + `grilling`） |
| idea → ship 全流程 | `setup-matt-pocock-skills` + `grill-with-docs` + `grilling` + `domain-modeling` + `to-prd` + `to-issues` + `implement` + `tdd` + `code-review` |
| 修 bug | `diagnosing-bugs`（独立） |
| 整理 issue | `setup-matt-pocock-skills` + `triage` + `grilling` + `domain-modeling` |
| 写更好的 skill | `writing-great-skills`（独立） |
| 不知道要什么 | `ask-matt`（先装这个，它会告诉你还需要什么） |
