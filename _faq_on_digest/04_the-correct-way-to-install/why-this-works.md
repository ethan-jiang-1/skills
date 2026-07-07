# 补充：为什么这样就够了

## ask-matt 是动态路由器

来自 `writing-great-skills` 的 router pattern：

> "When user-invoked skills multiply past what you can remember, that piled-up cognitive load is cured by a router skill: one user-invoked skill that names the others and when to reach for each."

`ask-matt` 正是这个 router。它不只是列 skill 名字——它把 skill 组织成**流（flow）**：

- 主流程：`grill-with-docs` → `to-prd` → `to-issues` → `implement`
- 匝道：`triage`（bug/request 积压）、`diagnosing-bugs`（东西坏了）
- 独立：`research`、`prototype`、`grill-me`

你输入 `/ask-matt`，描述你的情况，它告诉你走哪条路、用哪个 skill。你不需要提前知道 `to-issues` 和 `to-prd` 的区别——`ask-matt` 会告诉你。

## 随用随装的流程

1. 遇到情况 → `/ask-matt`
2. ask-matt 说"你应该用 `/triage`"
3. 发现还没装 → `cp -r skills/engineering/triage ~/.claude/skills/triage`
4. 继续工作

每个 skill 是自包含目录，拷过去就生效。不需要重启 agent。不存在"装一个必须配一堆"的情况——个别有依赖的（如 `implement` 需要 `tdd` + `code-review`），`ask-matt` 或 skill 本身会提示你。

## 和"全装"的区别

| | 全装 | 这 3 个 + 按需 |
|---|---|---|
| **初始量** | 23 个目录 | 3 个目录 |
| **model-invoked context** | ~900 tokens | ~100 tokens（仅 grilling） |
| **认知负担** | 需要知道什么时候用哪个 | `/ask-matt` 替你记 |
| **用不到的 skill** | 占着位子 | 不存在，没装 |
| **需要新 skill 时** | 已经有了，但你可能不知道 | 动态发现，当场装 |

## 这也回答了前面 3 个问题

- **01（选择性安装）**：不用纠结选哪个——初始 3 个，其余 `ask-matt` 说了算
- **02（context 过载）**：只装 3 个，model-invoked 仅 `grilling` 一个 (~100 tokens)
- **03（slash 配置）**：拷过去就生效，没有配置步骤
