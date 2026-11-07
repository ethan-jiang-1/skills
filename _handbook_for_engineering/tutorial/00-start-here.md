# 00 从这里开始（Start Here）

这不是一份要求你先掌握完整流程、所有术语和全部命令的说明书。它是一段教程：先带你处理一个最常见、也最容易让 AI 工作跑偏的问题，再在需要时带你走下一段。

## 0.1 你不需要先写好需求

很多人使用 AI 时卡住的地方并不是“不会让它生成东西”，而是下面三件事：

1. 脑中有一个想法，却不知道该从哪里说起。
2. 说了很多，仍不知道哪些话是真正的目标，哪些只是随口想到的方案。
3. AI 给出一段很流畅的理解或代码，却不知道它到底有没有理解对。

这本手册先不要求你解决全部问题。第一段只解决一件事：**把一句模糊的话，变成你和 AI 都能复述、也能纠正的共同问题。**

![从不完整原话走到共同问题](./figures/00-first-question.svg)

*从一句原话进入就够了；后面的每一步都只为了让下一句更准确。*

这正是 [**`/grill-me`**](../../skills/productivity/grill-me/SKILL.md) 和 [**`/grill-with-docs`**](../../skills/engineering/grill-with-docs/SKILL.md) 最重要的作用。它们不是把你的想法“包装得更专业”，而是让尚未成形的需求逐步显形：AI 查它能查的事实，问人必须作出的决定，带着推荐复述自己的理解，直到你能说“对，这才是我们要解决的事”。

## 0.2 先走第一段

带着一条真实但不完整的原话进入 [01 从一句模糊的话开始](./01-define.md)。例如：

> “把群里的访问申请做成网页，审批快一点。”

> “让 Agent 自动查完，告诉我能不能合作。”

不要先把它改写成 PRD，也不要先读完整定义、设计、测试和发布流程。`01` 会让你实际体验一次 grilling，并在得到一个小而可信的结果后停下来。

如果你还没有安装 skills，也可以先阅读这段体验。理解“AI 应怎样问、你怎样判断它是否理解”比记住命令更重要。

## 0.3 第一座山：先把需求弄对

`01` 之后，不要跳进完整手册。沿着 [教程地图](./README.md) 继续走，每一段都只增加一个新的困难：

| 台阶 | 你会获得什么 |
| --- | --- |
| [02 给共同问题一套共同语言](./02-give-words-a-home.md) | 两三个不会被人和 AI 混用的关键术语。 |
| [03 不确定时，先把问题问对](./03-answer-one-unknown.md) | 一个知道该问谁、靠什么回答、何时停止的未知项。 |
| [04 把说清楚的事交给下一次工作](./04-carry-agreement-forward.md) | 一份不依赖聊天记忆、能让下一位继续的最小共同记录。 |

这座山走完时，你没有被要求掌握所有工程方法，却已经掌握了整套 skills 最重要的起点：需求不必由你一次写对，但 AI 必须被要求把它问对、复述对，并留下能够继续使用的理解。

## 0.4 先继续教程，需要时再查手册

第一座山走完后，默认继续 [第二座山的第一步：让一个承诺变成看得见的行为](./05-turn-a-promise-into-behavior.md)。你不需要先读设计、代码、测试和发布的完整方法。

后面的手册内容之所以存在，不是因为你必须先学完它们才有资格开始，而是因为真实工作有时会暴露更具体的卡点：怎样设计模块、怎样拆票、怎样处理真实 red、怎样交付，以及怎样让更多参与者继续。

遇到那个具体问题时，再按情境进入 [手册目录](../manual/README.md)：

- 需要把承诺变成行为、模块或工作包：[设计与计划](../manual/design-and-plan.md)；
- 需要实现一小步，或安排受控执行：[构建](../manual/build.md)；
- 需要验证、评审或处理真实 red：[验证](../manual/verify.md)；
- 需要交付、运行和演进：[交付、运行与演进](../manual/ship-run-evolve.md)；
- 需要多人、人机或多智能体协作：[组织内协作](../manual/collaboration.md)。

## 0.5 只在需要时安装和启用 skills

阅读这本手册或练习它的思路，不需要安装任何东西。想实际调用 skill 时再按你的 harness 选择入口（同一个 harness 只装一条；装两条会让每个 skill 出现两份）：

| 你的情况 | 现在要做什么 |
| --- | --- |
| 在 Claude Code 中使用整套托管 skills | 运行 `claude plugin install mattpocock-skills@claude-plugins-official`，默认自动更新。 |
| 在 Codex / Copilot CLI / VS Code 中使用整套托管 skills | Codex：`codex plugin marketplace add mattpocock/skills`，再 `codex plugin add mattpocock-skills@mattpocock`；Copilot 与 VS Code 的命令见仓库安装说明。三条路线都会自动更新。 |
| 在其他 agent 中选择性安装，或想编辑 skill 文件 | 运行 `npx skills@latest add mattpocock/skills`，并包含 `setup-matt-pocock-skills`；Gemini CLI 用 `gemini skills install`。 |

完整的安装选项、更新方式和取舍以仓库根目录的 [安装说明](../../README.md#installation-30-second-setup) 为准。安装后，若你要在一个代码库里使用 [**`/grill-with-docs`**](../../skills/engineering/grill-with-docs/SKILL.md) 或其他工程 skill，先在这个仓库运行一次 [**`/setup-matt-pocock-skills`**](../../skills/engineering/setup-matt-pocock-skills/SKILL.md)。它配置当前仓库，而不是每次接到任务都要重新执行的步骤。只用没有代码库的 [**`/grill-me`**](../../skills/productivity/grill-me/SKILL.md) 时，不需要这一步。

现在不必继续看地图。带着你的原话，进入 [01 从一句模糊的话开始](./01-define.md)。
