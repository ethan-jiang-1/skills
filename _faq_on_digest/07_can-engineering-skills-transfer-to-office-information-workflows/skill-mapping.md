# 哪些 skill 可直接用，哪些应改造？

> [FAQ 首页](../README.md) · [主回答](./answer.md) · [Skill Graph](../../_digest/patterns/skill-graph.md)

判断标准不是 skill 放在哪个 bucket，而是它的**完成条件是否依赖代码世界**。如果一个 skill 的价值来自澄清、研究、外部化状态或交接，它通常可直接使用；如果它要求编译、测试、Git、PR 或代码库探索，就应保留方法、重写执行协议。

## 可以直接纳入办公工作流

| Skill | 为什么可直接使用 | 一个具体时机 |
| --- | --- | --- |
| `/grill-me`、`/grilling` | 面试目标、取舍和决定本来就是领域无关的。 | 收到“帮我做个方案/汇报”时，先澄清它要推动的决定。 |
| `/research` | 高可信来源、带 citation 的结论和可复查的 Markdown artifact 对任何有笔记落点的知识工作都成立（落点按既有约定，没有约定时由 agent 自选并说明）。 | 报告中的关键数据、政策、客户信息需要核实时。 |
| `/handoff` | 把当前 context 压缩为可携带的状态，与代码无关。 | 一轮调研或起草结束，要把上下文带到别处时（换 harness、换目录、交给同事或中途分叉；同 harness 同目录只是太长时用 `/compact`）；对人际协作再将结论写入共享 brief。 |
| `/teach` | 可以把反复出现的办公流程变成带状态的学习空间。 | 团队要学习某种报告、分析或客户沟通方法时。 |
| `/to-questionnaire` | 不 interview 你关于 subject（你也不知道），而是 interview 你关于 send——领域无关。 | 关键口径在某个不在场的同事或客户手里，需要异步取回时。 |
| `/wait-what` | 澄清沟通是纯语言活动，与代码无关。 | agent 的消息用了你看不懂的术语或跳了步，需要它重新表达时。 |
| `/wizard` | 它生成的是"引导人完成只有人能做的步骤"的交互脚本，本身不绑定代码，但产出是 bash 脚本：先读 repo（`.env`、README、CI workflow），把值写进 `.env` / GitHub secrets，并用 `bash -n`、`shellcheck` 验证。 | 需要走第三方后台、配权限或做一次性导出迁移时；无 repo、无 CI 的办公场景要改写入目标与验证方式。 |
| `/writing-for-agents` | 它讨论的是如何让 agent 过程可预测，不是如何写代码。 | 某类报告、投标材料或调研反复出现，值得固化为专用 skill 时。 |

## 应迁移方法、重写协议

| 现有 skill / 模式 | 保留的思想 | 办公场景应改成什么 |
| --- | --- | --- |
| `/grill-with-docs`、`/domain-modeling` | 共享语言、持久背景、决策记录 | 一个业务 `GLOSSARY.md`、术语表、口径表和决策日志。 |
| `/to-spec` | 不重开访谈，只把已对齐的信息编译成后续消费者可用的契约。 | `to-artifact-brief`：受众、目标决定、核心主张、证据、范围、约束、验收条件。 |
| `/to-tickets` | 小工作包、显式依赖、可验收完成条件。 | `to-work-packages`：事实核验、访谈、数据准备、大纲、制作、审阅等有 owner 的工作包。 |
| `/triage` | 先验证和分类原始输入，再决定是否进入生产流程。 | `intake-triage`：区分紧急、信息不足、重复请求、需人工决定和可交给 agent 的请求。 |
| `/wayfinder` | 在目标尚不清晰时先解决决策，不把未知伪装成计划。 | 跨部门大项目的决策地图；仍可用 tracker，但 ticket 内容改成决策问题。 |
| `/prototype` | 用廉价、可反应的东西提高讨论保真度。 | 大纲、storyboard、示例页、图表草稿或两种叙事版本。 |
| `/diagnosing-bugs` | 先建立反馈，再复现、缩小、假设、验证（复盘另由 `/retro` 承担）。 | 诊断“报告总被打回”“数据总不一致”等重复质量故障。 |
| `/tdd`、`/code-review` | 在生产前定义可观察标准，并从独立维度审查结果。 | `artifact-acceptance` 与 `artifact-review`：证据、受众、结构、呈现、合规。 |
| `/codebase-design` | 复杂性应被收进少量深接口。 | 设计可复用的模板、数据口径、素材库与知识库，而不是让每份报告从零拼起。 |
| `/improve-codebase-architecture` | 改进应从真实热点出发、以证据提案，而不是凭印象重构。 | 定期审视哪些模板、口径、素材库反复制造摩擦，选出最值得收拢的一个。 |
| `/retro` | 复盘改进的是工作环境而非单次产物；机械错误上确定性检查，判断题才进人写的规则。 | 一轮办公加工结束后，把"这次为什么返工"变成 checklist、模板修订或流程 gate，而不是让大家"下次注意"。 |

## 不应直接调用现有正文

| Skill | 原因 |
| --- | --- |
| `/implement` | 它明确要求实现 spec/ticket、运行测试、code review 并提交 Git。办公交付需要另一条生产协议。 |
| `/implement-spec` | 它把 tickets 当 task graph、在 worktree 里并行实现并汇入 integration branch——绑定 Git 与代码验证，与 `/implement` 同理。 |
| `/pr` | 它塑形的是 pull request body（diff 可视化、测试证据、merge danger），前提是"改动以 PR 合入"。办公交付的评审包需要自己的形态。 |
| `/setup-matt-pocock-skills` | 它配置工程 tracker、triage labels 和领域文档；办公团队需要自己的权限、文件位置、审阅角色和交付渠道 setup。 |
| `/ask-matt` | 它是这套工程 skill 的 router，不知道办公团队后来定义的新能力。新的办公 skill 集合应该有自己的 router。 |

## 已有的草稿可以提供灵感，但不是默认依赖

`skills/in-progress/loop-me` 已经把“反复出现的生活或工作模式”看成可被规范化和委派的 loop，并提出将人工 checkpoint 尽量推迟、只交付决策就绪 brief。这个思路非常接近办公自动化，但它仍是 `in-progress/`，不属于 promoted 支持集合。

同样，`writing-fragments`、`writing-shape` 和 `writing-beats` 对内容产出有探索价值。它们应被当作设计材料或试验，而不是未经验证地要求整个团队安装。（`to-questionnaire` 已于 2026-08 毕业进 productivity promoted，上移到"可以直接纳入"表。）
