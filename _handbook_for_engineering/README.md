# AI 辅助工程手册（Handbook for Engineering）

这是一份面向软件产品生命周期（Software Development Life Cycle, SDLC）参与者的独立手册，讨论人和 AI 如何共同交付及演进软件产品。

## 服务对象 / Audience

只要工作直接服务于公司或组织内部软件产品的定义、设计、构建、验证、交付、运行或演进，就属于本手册的读者范围，包括产品、设计、研发、QA、技术管理与运行相关角色。读者不必是传统意义上的程序员；未来的角色会更趋多面手，但仍共同服务于软件产品生命周期。

## 读者起点 / Reader Baseline

本手册假设读者已能熟练使用 AI，也已具备产品研发或 SDLC 的基本语言。它不教基础工具操作或提示词入门；重点是帮助中高级实践者把 AI 纳入更可靠的工程判断、协作和交付系统。

## 范围 / Scope

本手册关注如何把问题、决定和需求推进为可验证、可交付、可演进的软件结果。

**涵盖**：需求与目标澄清、领域语言、spec、工作拆分、代码、测试、评审、架构、发布、运行、交接，以及传统代码和智能体（agent）等软件产物。

**不涵盖**：脱离软件产品生命周期的业务信息加工；特定行业或产品策略本身；泛泛的 AI 工具教学和提示词清单；个人创作者没有协作、审核或交接需求的单人试验。

## 定位与学习方式 / Positioning and Learning

本手册讲的是可独立成立的工程方法，不是当前 skill 集合的使用说明。现有 skill 可以作为方法的可运行实现或示例，但读者无需安装它们才能理解和实践手册内容。

工程实践具有较强的依赖关系，因此本手册会提供系统路径（systematic path），帮助读者理解从问题到软件交付的整体模型。在具体问题处，它也会说明什么问题适合选择哪条 skill，以及那条 skill 能帮助完成什么工作。

## 组织内协作 / Organizational Collaboration

本手册关注组织内工程（organizational engineering），而不是个人怎样随意使用 AI 写一段代码。软件产品可以由一个或多个人、一个或多个智能体共同完成；无论组合如何，都需要共享语言、明确的 artifact owner、可验证质量门、审查与交接。产品目标、事实确认、批准和最终责任始终由具名的人拥有；这些协作约定是工程方法存在的理由。

组织内协作会有专门的实战章节，而不只是分散在其他页面中的注意事项。读者需要实际学会如何把人、智能体、artifact、审核和交接组织成能运行的协作。

## 总体结构 / Overall Structure

本手册按全链路结构（end-to-end lifecycle structure）组织：

```text
定义 → 设计 → 构建 → 验证 → 交付与运行 → 演进
```

这不是把每个人锁进同一条流水线，而是让读者看见软件产品从模糊问题到可运行产物的依赖关系。代码、测试、PR、架构、发布和智能体都将在这条主线中出现。

## 从当前问题进入 / Start With Your Current Work

可以按定义、设计、构建、验证、交付与演进的顺序完整阅读，也可以从手头最真实的卡点进入。每章会指出应留下什么 artifact、何时输入哪条命令、为什么此刻适合它、如何回到上游或交给下游。

| 你现在遇到的问题 | 从这里开始 | 读完带走什么 |
| --- | --- | --- |
| 用户、产品或运行方说法仍混在一起，团队还不能可靠开工 | [01 定义 / Define](./01-define.md) | 共同问题、事实状态、可改变决定的证据与可执行 spec |
| 意图已稳定，却不知道如何形成行为、模块和可推进的工作 | [02 设计与计划 / Design and Plan](./02-design-and-plan.md) | 可观察行为、模块形状、垂直工作包与 blocker 图 |
| 已有一张可领取工作包，需要人和 AI 在有限范围内实现 | [03 构建 / Build](./03-build.md) | 先有反馈的小步实现、任务上下文包和完成记录 |
| 测试绿了却不确定是否兑现了承诺，或出现了真实 red | [04 验证 / Verify](./04-verify.md) | 验证回路、承诺证据、双轴评审与失败回流 |
| 需要决定是否交付、理解运行信号，或减少反复返工 | [05 交付、运行与演进 / Ship, Run and Evolve](./05-ship-run-evolve.md) | 交付风险结论、运行信号记录与可验证的持续改进 |
| 多人、人机或多智能体要共同推进、汇合或换手 | [06 组织内协作 / Organizational Collaboration](./06-collaboration.md) | 协作约定、集成收据、汇合与交接包 |

全书由两条贯穿案例把方法落到具体结果：蓝色案例是项目访问申请与审批的传统 Web 应用；绿色案例是合作方背景调研 Agent，重点处理复杂资料收集、身份不确定性和人工批准。它们不是限定读者行业的模板，而是让同一套方法在传统程序和 agentic workflow 中都可见。

## 从问题想到命令 / Commands From Symptoms

不需要背完 skill 目录。先按自己看见的症状选一个入口；命令的结果必须写回现有的 `CONTEXT.md`、spec、ticket、测试、评审包或交接 artifact，不能只留在聊天里。

> [!IMPORTANT]
> **只有粗体、可点击的 `/...` 才是本仓库可直接调用的 Skill / slash command。** 命令牌的高亮底色仅用于快速扫描，不承载额外步骤或命令语义；第 02 章为避免它与设计概念混淆，刻意只保留粗体链接。先读同一行的触发症状和“调用前给 AI 什么”，再输入命令；命令名称本身不是一条脱离 artifact 的建议。

| 你现在能说清的症状 | **直接调用的 Skill / Slash Command** | 为什么是它 | 产出接到哪里 |
| --- | --- | --- | --- |
| 第一次在这个代码库使用工程 flow，尚未配置 issue tracker、triage 标签或领域文档位置 | <mark>**[`/setup-matt-pocock-skills`](../skills/engineering/setup-matt-pocock-skills/SKILL.md)**</mark> | 这是一次性仓库配置；后续 `/to-spec`、`/to-tickets`、`/triage`、`/wayfinder` 与 `/code-review` 才知道该读写哪里 | 仓库的 agent 配置与 `docs/agents/`；配置完成后从 `/ask-matt` 或已知症状的直接命令进入 |
| 还说不清问题属于定义、设计、bug、计划还是评审 | <mark>**[`/ask-matt`](../skills/engineering/ask-matt/SKILL.md)**</mark> | 它是 router，帮助给当前问题命名并选 flow | 它指出的下一条 skill；不是每个任务的必经入口 |
| 有代码库，但目标、边界或关键取舍尚未共同确认 | <mark>**[`/grill-with-docs`](../skills/engineering/grill-with-docs/SKILL.md)**</mark> | 用一次一个决定的面试把分歧变成 glossary、ADR 或可继续的问题 | `CONTEXT.md`、ADR、变更工作卡，然后是 spec |
| 没有可维护的代码库，只需要把一个计划或设计想清 | <mark>**[`/grill-me`](../skills/productivity/grill-me/SKILL.md)**</mark> | 同样的面试协议，但不假设 repo 或长期文档 | 已确认决定，之后视需要进入研究、原型或工程工作区 |
| 关键答案应该来自官方文档、源代码、规格或一手系统资料 | <mark>**[`/research`](../skills/engineering/research/SKILL.md)**</mark> | 后台 agent 只查拥有答案的来源，并留下带引用的笔记 | 事实底稿、变更工作卡或 spec |
| 状态、交互、业务逻辑或 UI 靠讨论无法决定 | <mark>**[`/prototype`](../skills/engineering/prototype/SKILL.md)**</mark> | 用一个可观察的最小程序回答一个具体问题 | 原型结论回写到定义、行为或模块设计 |
| 这是一项巨大、目标可见但路线还看不清的工程 | <mark>**[`/wayfinder`](../skills/engineering/wayfinder/SKILL.md)**</mark> | 先清掉阻塞路线的决定，形成可推进的 decision map | 稳定后进入 `/to-spec`，而不是直接编码 |
| 收到的是外部 bug 报告或功能请求，信息不完整 | <mark>**[`/triage <issue-or-PR>`](../skills/engineering/triage/SKILL.md)**</mark> | 先验证、分类和补齐事实，形成 agent-ready issue | 确认后的 issue，随后由 `/implement` 接手 |
| 已出现真实 bug、回归、偶发错误或性能退化 | <mark>**[`/diagnosing-bugs`](../skills/engineering/diagnosing-bugs/SKILL.md)**</mark> | 先建立会 red 的紧反馈回路，再验证假设 | 最小复现、失败回流记录和回归证据 |
| 当前对话已有稳定结论，需要多人、多 session 或 tracker 消费 | <mark>**[`/to-spec`](../skills/engineering/to-spec/SKILL.md)**</mark> | 不重开访谈，把已经达成的共识整理为可实现规格 | spec；多 session 工作再进入 `/to-tickets` |
| spec 已稳定，需要可独立领取、带 blocker 的工作 | <mark>**[`/to-tickets`](../skills/engineering/to-tickets/SKILL.md)**</mark> | 把计划拆成可验证的垂直切片，而非按技术层分工 | tickets；每张由 `/implement` 在新上下文中处理 |
| 手里已有 agent-ready ticket，准备实现一个完整工作包 | <mark>**[`/implement`](../skills/engineering/implement/SKILL.md)**</mark> | 它以 `/tdd` 驱动小步实现，并在收尾调用 `/code-review` | 可审查 diff、验证记录和提交 |
| 只需为一个具体行为建立 red -> green 回路 | <mark>**[`/tdd`](../skills/engineering/tdd/SKILL.md)**</mark> | 它先建立独立反馈，不让实现先于证据 | 行为测试、最小实现和回归保护 |
| 需要对固定 diff 做 standards 与 spec 两轴合入审查 | <mark>**[`/code-review <fixed-point>`](../skills/engineering/code-review/SKILL.md)**</mark> | 两条独立评审轴避免“测试绿了”或“看起来不错”成为结论 | 合入评审包与具名合入决定 |
| 词义、状态或责任边界互相冲突 | <mark>**[`/domain-modeling`](../skills/engineering/domain-modeling/SKILL.md)**</mark> | 主动收紧共同语言，避免实现或测试各自理解业务 | `CONTEXT.md`、必要时 ADR 或更新的 spec |
| 模块接口、seam、重复规则或测试切口有问题 | <mark>**[`/codebase-design`](../skills/engineering/codebase-design/SKILL.md)**</mark> | 用深模块词汇重新收拢复杂度，并找到真实测试表面 | 模块形状、接口、不变量与后续行为验证 |
| 代码库重复出现维护摩擦，尚不确定最值得改哪里 | <mark>**[`/improve-codebase-architecture`](../skills/engineering/improve-codebase-architecture/SKILL.md)**</mark> | 扫描真实热点并提出有证据的改进候选 | 改进提案；必要时 `/wayfinder` 或 `/to-spec` |
| 要换 agent、换 session 或临时中断，但长期事实已回写 | <mark>**[`/handoff <next-session-purpose>`](../skills/productivity/handoff/SKILL.md)**</mark> | 压缩当前对话，不复制权威 artifact | 临时交接文档；下一 session 重新引用权威来源 |
| Git merge / rebase 已出现文本冲突，双方意图已清楚 | <mark>**[`/resolving-merge-conflicts`](../skills/engineering/resolving-merge-conflicts/SKILL.md)**</mark> | 从两侧来源和意图解决冲突，并运行项目检查 | 已验证的合并 / rebase；语义冲突则回到定义或 spec |

命令形式假设已安装本仓库的 skill 插件。首次在一个新代码库使用依赖 tracker 的工程 flow 时，先运行一次 `/setup-matt-pocock-skills`；它不是每项工作都要重复的步骤。`/ask-matt` 的价值是处理“我还不知道该问什么”的时刻；一旦症状可命名，就直接输入上表对应命令。每个章节会把这个总表缩小为当前工作面真正需要的命令卡，并说明调用前应带上什么 artifact。

## 章节承诺 / Chapter Promise

本手册不以抽象理论为中心。每个实战章节（practice chapter）从一个具体工程环节或问题开始，并让读者带走一项可落地的做法。章节至少会说明：

- 当前要解决什么；
- 应做出什么 artifact、判断或验证；
- 可以怎样执行，以及何时选择哪条 skill；
- 多人或多个智能体参与时，责任、审核和交接如何安排；
- 怎样判断这次练习已经完成。

每个单元会在首次推荐可直接调用的 skill 前写出一张命令卡：何时触发、调用前的 artifact、精确 slash command、为何此刻使用、产出回写位置和下一道质量门。工程专用 skill 不会被用成与当前问题无关的快捷键。

“为什么这些方法有效”以及更深的系统理论，会放在章节尾部或进阶阅读中，而不会阻塞读者先解决眼前工作。

## 写作约定 / Writing Convention

- 正文与解释优先使用中文。
- 关键术语第一次出现时写作“中文（English）”，例如“产物（artifact）”。
- 文件路径、命令、代码和产品已有名称保留其原有写法。

`CONTEXT.md` 是本手册的术语表，不是章节大纲或草稿。当前的写作与章节规划保存在 [PLAN.md](./PLAN.md)。
