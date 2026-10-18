# 手册（Manual）

这里不是第二门按顺序上的课程。你已经走过 [教程（tutorial）](../tutorial/README.md)，或至少已经能说出眼前卡住的工程问题时，从下面直接查；每页保留完整方法、案例、模板、命令卡和质量门。

## 从当前问题进入

| 你现在卡在哪里 | 打开这页 | 读完带走什么 |
| --- | --- | --- |
| 需求、事实、术语、证据或 spec 还不稳定 | [定义：把共同问题做扎实](./define.md) | 共同问题、事实状态、能改变决定的证据和可执行 spec。 |
| 承诺已稳定，却不知道怎样形成行为、模块和工作包 | [设计与计划](./design-and-plan.md) | 可观察行为、模块形状、垂直工作包与 blocker 图。 |
| 已有工作包，要在明确边界内实现 | [构建](./build.md) | 先有反馈的小步实现、任务上下文包和完成记录。 |
| 测试绿了却不确定是否兑现承诺，或出现真实 red | [验证](./verify.md) | 验证回路、承诺证据、双轴评审与失败回流。 |
| 要决定是否交付、理解运行信号、减少反复返工，或处理多轮之后堆积的旧承诺 | [交付、运行与演进](./ship-run-evolve.md) | 交付风险结论、运行信号记录、可验证的持续改进，以及承诺退役记录与上下文计划。 |
| 多人、人机或多智能体要共同推进、汇合或换手 | [组织内协作](./collaboration.md) | 协作约定、集成收据、汇合与交接包。 |

## 从问题想到命令

不需要背完 skill 目录。能说清症状时，直接调用对应命令；还说不清问题属于定义、设计、bug、计划还是评审时，再用 `/ask-matt` 找入口。命令结果必须回写到 `GLOSSARY.md`、spec、ticket、测试、评审包或交接 artifact，不能只留在聊天里。

| 你现在能说清的症状 | 直接调用的 Skill / Slash Command | 为什么是它 | 产出接到哪里 |
| --- | --- | --- | --- |
| 第一次在这个代码库使用工程 flow，尚未配置 issue tracker、triage 标签或领域文档位置 | [**`/setup-matt-pocock-skills`**](../../skills/engineering/setup-matt-pocock-skills/SKILL.md) | 这是一次性仓库配置；后续工程 skills 才知道该读写哪里。 | 仓库的 agent 配置与 `docs/agents/`。 |
| 还说不清问题属于定义、设计、bug、计划还是评审 | [**`/ask-matt`**](../../skills/engineering/ask-matt/SKILL.md) | 它是 router，帮助给当前问题命名并选 flow；在两个 phase 之间拿不准该 Continue、clear、handoff、subagent 还是 compact 时，它也提供有序决策树。 | 它指出的下一条 skill。 |
| 有代码库，但目标、边界或关键取舍尚未共同确认 | [**`/grill-with-docs`**](../../skills/engineering/grill-with-docs/SKILL.md) | 用逐轮 frontier 访谈把分歧变成 glossary、ADR 或可继续的问题。 | `GLOSSARY.md`、ADR、变更工作卡，然后是 spec。 |
| 没有可维护的代码库，只需要把一个计划或设计想清 | [**`/grill-me`**](../../skills/productivity/grill-me/SKILL.md) | 同样的面试协议，但不假设 repo 或长期文档。 | 已确认决定，之后视需要进入研究、原型或工程工作区。 |
| 关键答案应该来自官方文档、源代码、规格或一手系统资料 | [**`/research`**](../../skills/engineering/research/SKILL.md) | 后台 agent 查拥有答案的来源，并留下带引用的笔记。 | 事实底稿、变更工作卡或 spec。 |
| 状态、交互、业务逻辑或 UI 靠讨论无法决定 | [**`/prototype`**](../../skills/engineering/prototype/SKILL.md) | 用一个可观察的最小程序回答一个具体问题。 | 原型结论回写到定义、行为或模块设计。 |
| 关键信息在某个不在场的人脑子里，查资料或做实验都拿不到 | [**`/to-questionnaire`**](../../skills/productivity/to-questionnaire/SKILL.md) | 不 interview 你关于 subject（你也不知道），而是 interview 你关于 send——发给谁、需要拿回什么。 | `to-questionnaire-<slug>.md` 发出后继续推进其他工作；回信后结论回写工作卡或事实底稿。 |
| 这是一项巨大、目标可见但路线还看不清的工程 | [**`/wayfinder`**](../../skills/engineering/wayfinder/SKILL.md) | 先清掉阻塞路线的决定，形成可推进的 decision map。 | 稳定后进入 `/to-spec`，而不是直接编码。 |
| 收到的是外部 bug 报告或功能请求，信息不完整 | [**`/triage`（说明要看的 issue / PR）**](../../skills/engineering/triage/SKILL.md) | 先验证、分类和补齐事实，形成 agent-ready issue（仓库若把外部 PR 当作请求面，`/triage` 也处理 PR；setup 时该开关默认关闭）。 | 确认后的 issue，随后由 `/implement` 接手。 |
| 已出现真实 bug、回归、偶发错误或性能退化 | [**`/diagnosing-bugs`**](../../skills/engineering/diagnosing-bugs/SKILL.md) | 先建立会 red 的紧反馈回路，再验证假设。 | 最小复现、失败回流记录和回归证据。 |
| 当前对话已有稳定结论，需要多人、多 session 或 tracker 消费 | [**`/to-spec`**](../../skills/engineering/to-spec/SKILL.md) | 不重开访谈，把已经达成的共识整理为可实现规格。 | spec；多 session 工作再进入 `/to-tickets`。 |
| spec 已稳定，需要可独立领取、带 blocker 的工作 | [**`/to-tickets`**](../../skills/engineering/to-tickets/SKILL.md) | 把计划拆成可验证的垂直切片，而非按技术层分工。 | tickets；每张由 `/implement` 在新上下文中处理，或整份交给 `/implement-spec` 并行推进。 |
| 整份 spec 已切成 tickets，想一口气并行实现而不是逐张领取 | [**`/implement-spec`**](../../skills/engineering/implement-spec/SKILL.md) | 把 tickets 当 task graph，implementer subagent 跨 ready frontier 并发，落在同一条 integration branch 上。 | integration branch 与一次 `/code-review` 结论。 |
| 手里已有 agent-ready ticket，准备实现一个完整工作包 | [**`/implement`**](../../skills/engineering/implement/SKILL.md) | 它以 `/tdd` 驱动小步实现，并在收尾调用 `/code-review`。 | 可审查 diff、验证记录和提交。 |
| 只需为一个具体行为建立 red -> green 回路 | [**`/tdd`**](../../skills/engineering/tdd/SKILL.md) | 它先建立独立反馈，不让实现先于证据。 | 行为测试、最小实现和回归保护。 |
| 需要对固定 diff 做 standards 与 spec 两轴合入审查 | [**`/code-review <fixed-point>`**](../../skills/engineering/code-review/SKILL.md) | 两条独立评审轴避免“测试绿了”或“看起来不错”成为结论。 | 合入评审包与具名合入决定。 |
| 工作要以 PR 形式提交，需要写 PR body | [**`/pr`**](../../skills/engineering/pr/SKILL.md) | model-invoked，写 PR 时自动触发：改动的最小可视化、before / after 证据、one-way / two-way door 判断。 | Summary + Evidence + Merge Danger 三段 PR body。 |
| 词义、状态或责任边界互相冲突 | [**`/domain-modeling`**](../../skills/engineering/domain-modeling/SKILL.md) | 主动收紧共同语言，避免实现或测试各自理解业务。 | `GLOSSARY.md`、必要时 ADR 或更新的 spec。 |
| 模块接口、seam、重复规则或测试切口有问题 | [**`/codebase-design`**](../../skills/engineering/codebase-design/SKILL.md) | 用深模块词汇重新收拢复杂度，并找到真实测试表面。 | 模块形状、接口、不变量与后续行为验证。 |
| 代码库重复出现维护摩擦，尚不确定最值得改哪里 | [**`/improve-codebase-architecture`**](../../skills/engineering/improve-codebase-architecture/SKILL.md) | 扫描真实热点并提出有证据的改进候选。 | 候选机会报告（写在 OS 临时目录的 HTML，不进 repo）；选定一个后再进入 `/codebase-design` 或 `/grill-with-docs`。 |
| 一轮构建结束（尤其跑偏的那种），想让 agent 下次少犯同样的错 | [**`/retro`**](../../skills/engineering/retro/SKILL.md) | 复盘 session 本身，改进对象是 agent 环境：导航指针、自动化检查、coding standards、steering 文件、工具。 | 按严重程度排序的环境改进清单；机械错误变成确定性检查。 |
| 需要配 CI secret、provision 基础设施、走第三方 dashboard、或执行只有人能做的一次性迁移 / 切换 | [**`/wizard`**](../../skills/engineering/wizard/SKILL.md) | agent 碰到人机边界时自动触发——生成交互式 bash 向导，打开每个 URL、捕获每个值、写入 `.env` 和 GitHub secrets。 | 可运行的向导脚本；跑完后环境前提就绪，工程 skills 可以继续。 |
| 要换 harness、换目录 / repo、交给同事或中途分叉，但长期事实已回写（同 harness 同目录的普通换 session 用 `/compact`） | [**`/handoff <next-session-purpose>`**](../../skills/productivity/handoff/SKILL.md) | 压缩当前对话，不复制权威 artifact。 | 临时交接文档；下一 session 重新引用权威来源。 |
| Git merge / rebase 已出现文本冲突，双方意图已清楚 | 无专门命令（上游 2026-09 v1.3.0 已移除 `/resolving-merge-conflicts`） | 直接让 agent 从两侧来源和意图解决冲突，并运行项目检查。 | 已验证的合并 / rebase；语义冲突则回到定义或 spec。 |
| 项目跑了很多轮，旧 spec 还开着，分不清哪一份还算数 | 无专门命令：给每份承诺写状态、找一个能宣布作废的人 | 退役是一个决定，不是一次编辑；没有 skill 能替你决定哪一份作废，缺的是 owner 而不是命令 | tracker 状态、spec 顶部状态行或索引行；完整方法见 [5.4](./ship-run-evolve.md) |
| agent 刚才的消息没跟上——它用了你不懂的术语、跳过了你缺的上下文，或表达过于复杂 | [**`/wait-what`**](../../skills/productivity/wait-what/SKILL.md) | 人触发后 agent 用 ASD-STE100 简易英语和 GLOSSARY.md 术语重新表达刚才的内容（仓库有多份词表时跟 `GLOSSARY-MAP.md` 找到正确那份）。`/grill-with-docs` 是事前预防（早早共享语言），这是事后纠正。 | 重新表达的清晰消息；如果仍不对，回到 grilling 对齐共同语言。 |

首次在一个新代码库调用工程 skill 前，先运行一次 [**`/setup-matt-pocock-skills`**](../../skills/engineering/setup-matt-pocock-skills/SKILL.md)；它不是每项工作都要重复的步骤。只使用没有代码库的 [**`/grill-me`**](../../skills/productivity/grill-me/SKILL.md) 时，不需要 setup。每篇手册页会把这张总表缩小为当前问题真正需要的命令卡。
