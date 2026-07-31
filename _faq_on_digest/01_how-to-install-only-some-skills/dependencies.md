# 补充：skill 依赖关系

大部分 skill 是独立的。少数有依赖：

## 硬依赖（需要先跑 setup）

这些 skill 依赖 `setup-matt-pocock-skills` 产出的配置文件（`docs/agents/issue-tracker.md` 等）：`triage`、`to-tickets`、`to-spec`、`code-review`。`wayfinder` 是**软依赖**——没跑 setup 时它会回退到本地 markdown tracker，不是必须的。

## 调用依赖（wrapper → engine）

| Wrapper | 需要的 Engine |
|---|---|
| `grill-me` | `grilling` |
| `grill-with-docs` | `grilling` + `domain-modeling` |
| `implement` | `tdd` + `code-review` |

## 完全独立的 skill（零依赖）

`grilling`、`handoff`、`teach`、`writing-great-skills`、`diagnosing-bugs`、`domain-modeling`、`codebase-design`、`prototype`、`research`、`tdd`、`resolving-merge-conflicts`、`ask-matt`

## 最小安装集速查

| 你想做什么 | 最少装哪些 |
|---|---|
| 面试一个想法 | `grilling` |
| idea → ship 全流程 | `setup-matt-pocock-skills` + `grill-with-docs` + `grilling` + `domain-modeling` + `to-spec` + `to-tickets` + `implement` + `tdd` + `code-review` |
| 大型迷雾项目规划 | `wayfinder` + `grilling` + `domain-modeling` + `research` + `prototype`（setup 未配置时 wayfinder 回退到本地 markdown） |
| 修 bug | `diagnosing-bugs`（独立） |
| 整理 issue | `setup-matt-pocock-skills` + `triage` + `grilling` + `domain-modeling` |
| 写更好的 skill | `writing-great-skills`（独立） |
| 不知道要什么 | `ask-matt`（先装这个，它会告诉你还需要什么） |
