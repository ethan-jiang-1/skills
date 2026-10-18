# Sync 0003: writing-for-agents 重命名 + grilling 全线升级 + skill 集合收束

**日期**: 2026-08-08

**上游合并范围**: PR #682 ~ PR #788

**提交跨度**: `2ab9580` → `84fdeff`（30 个合并 PR，99 个文件，+2324/−1545）

**版本标签**: v1.2.0、v1.2.2、v1.2.3（package.json / plugin.json 均为 1.2.3）

**本地合入**: `git fetch upstream` → main 快进到 `84fdeff` → `git merge main` 并入 ethan（无冲突）。

## 核心主题

上一批（0002）是「正名 + 封装」——术语统一、分发方式统一。这一批是「**文档工业化 + 集合收束 + grilling 升级**」：上游把 25 个 skill 的文档页全部重写到一套四段标准，删了 7 个不再维护的 skill（连带整个 personal bucket），把 grilling 从一次性拷问升级为逐轮边界访谈，把 writing-great-skills 从「写给 skill 作者」重构为「写给任何 agent 会读的文档」——受众和内容均大幅扩大，同时新增 wizard（交互式 bash 向导）和 wait-what（啰嗦灭火器）两个 skill。

## 按文件域拆解

### skills/productivity — writing-great-skills → writing-for-agents（最大单项变更）

| 维度 | PR | 变更 | 意义 |
|---|---|---|---|
| 重命名 + 重构 | #650 | writing-great-skills → writing-for-agents；删除 GLOSSARY.md；新增 SKILL-MECHANICS.md（frontmatter、invocation、router skill 规范） | 受众从"skill 作者"扩展到"任何 agent 消费的文档" |
| `*cache*` 引导词 | #682 | 新增 **cache** 引导词：文档不应复述 agent 自己查得到的环境事实（package.json scripts、目录结构等） | 用词约束：cache 是环境的副本，只在查询昂贵时才值得 |
| 页面重写 | #758 | 围绕"人们搞错的事情"重写 | 文档重点从介绍转为纠错 |
| Codex 元数据修复 | #766 | 补充 openai.yaml 使 skill 在 Codex 中 model-invokable | 双 harness 分发对齐 |

核心概念变更：新增 **context pointers**（上下文指针的两重工作）、**the two loads**（context load vs cognitive load）、**information hierarchy**（in-file step → in-file reference → disclosed reference）、**steps and completion criteria**（premature completion 防御）、**leading words**（引导词的双重锚定）、**Negation**（禁令的反效果）、**pruning**（sediment 沉积问题）。

### skills/ — skill 集合收束

| 维度 | PR | 变更 | 意义 |
|---|---|---|---|
| 删除 7 个 skill | #752 | 删 deprecated/design-an-interface、qa、request-refactor-plan、ubiquitous-language（4 个）；删 in-progress/batch-grill-me（1 个）；删 personal/edit-article、obsidian-vault（2 个）及整个 personal/ bucket | promoted 集合更精简；非 promoted bucket 从 4 个减到 3 个（misc、in-progress、deprecated） |
| wizard 毕业 | #680 | in-progress → engineering；生成交互式 bash 向导，引导人类完成 agent 无法自己做的步骤（配 credential、点第三方 dashboard、跑一次性迁移） | 新增 engineering skill——填补"agent 遇到人类才能过的墙"的场景 |
| wizard model-invoked | #762 | 设为 model-invoked（agent 碰到人机边界时自动触发） | 不再依赖用户手动调用 |
| wizard 去时间估算 | #783 | 删除 minutes estimate | 简化输出 |
| to-questionnaire 毕业 | #679 | in-progress → productivity | 新增 productivity skill——把"需要别人提供信息"的场景变成结构化的调查问卷 |
| wait-what 新增 | #751 | 全新的 productivity skill（user-invoked）：当 agent 的消息没传达清楚时，让它用简洁英语和 CONTEXT.md 术语重新表达 | "啰嗦灭火器"——事后纠正工具 |

### skills/productivity — grilling 全线升级

| 维度 | PR | 变更 | 意义 |
|---|---|---|---|
| round-by-round frontier interview | #593 | 从一次性拷问改为逐轮进行：每轮先确定 frontier（所有前置已 settle 的决策），问完整个 frontier 再等用户回答；每轮答案会推出新的 frontier | 访谈结构从"一连串问题"变成"逐轮推进的树" |
| fact/decision 分离 | #593 | fact 是 agent 的工作（查环境、dispatch sub-agent），从不问用户；decision 是用户的工作 | 各自负责自己能做的事 |
| 问题格式固定 | #593 | ❓ emoji 开头 + 粗体标题 + 推荐答案；去掉 Recommendation 标签 | 可预测的视觉格式 |
| grill-me 重构 | #755 | 从管道步骤重构为独立便携工具——不再绑定 grilling → handoff 链 | 更灵活的使用方式 |

### skills/engineering — ask-matt 路由 + prototype

| 维度 | PR | 变更 | 意义 |
|---|---|---|---|
| phase boundary decision tree | #750 | 新增 PHASE-BOUNDARIES.md：5 个选项（Continue、/clear、/handoff、Subagent、/compact），有序决策树，第一个 yes 就停 | 把"阶段之间该做什么"这个最模糊的决策变成结构化的树 |
| ask-matt 路由全面更新 | #750 #755 #751 | 所有路由描述重写：grill-me 不再绑定 handoff 链；新增 /wizard、/to-questionnaire、/wait-what、/grilling 入口；/handoff 场景收紧到 4 个；/compact 替代 /handoff 做默认跨 session 桥接 | 路由图随新 skill 和新哲学更新 |
| prototype LOGIC 分支 | #650 附近 | 从 TUI 终端程序改为**单文件 HTML demo**——可直接双击打开、可邮件分享、非开发者也能操作；新增 guided walkthrough tab 系统 | 原型产物从"开发者玩具"变成"可分享的交互式文档" |

### 基础设施 / 发布 / 文档

| 维度 | PR | 变更 | 意义 |
|---|---|---|---|
| 文档工业化 | #754 #757 #759 #761 #765 #767 | 25 个 docs 页全部按四段标准重写；去掉 Quickstart 块、去掉源码链接；统一中性第三人称；Common questions + "It's working if" 成为页面标配；AI Coding Dictionary 术语首次使用加链接 | 文档从"写得不错"变成"写得一致"——可规模化维护 |
| 安装故事收束 | #749 | 把安装措辞收束到 `.agents/install-block.md` 单一来源（README 未动，仍是两哲学三入口） | docs 页不再自写安装块 |
| plugin 版本自动同步 | #769 | 新增 scripts/sync-plugin-version.mjs——release 时自动从 package.json 同步 plugin.json 版本 | 消除手动版本不一致风险 |
| diagnosing-bugs 脱敏 | #779 | 新增 Redact 步骤：agent 在诊断前先识别并脱敏 API key、token、密码等 | 安全加固 |
| subagent dispatch 语言 | #781 | dispatch 指令改为 harness-neutral（不再假设特定 harness 的子 agent 语法） | 跨平台兼容 |
| changeset 精简 | #763 | 压缩 changeset，删除纯文档条目 | 变更日志更聚焦行为变更 |

## 对 `_digest/` 的影响

| 文件 | 影响程度 | 说明 |
|---|---|---|
| `skills/productivity/writing-great-skills.md` | 🔴 | 改名 `writing-for-agents.md` + 全面重写：受众扩大、概念体系重构（two loads、hierarchy、leading words、completion criteria） |
| `skills/engineering/wizard.md` | 🔴 | **新增**——wizard 毕业进 engineering（交互式 bash 向导） |
| `skills/productivity/to-questionnaire.md` | 🔴 | **新增**——to-questionnaire 毕业进 productivity |
| `skills/productivity/wait-what.md` | 🔴 | **新增**——全新 productivity skill |
| `skills/productivity/grilling.md` | 🔴 | round-by-round frontier interview 重写 + fact/decision 分离 + 问题格式固定 |
| `skills/engineering/ask-matt.md` | 🔴 | 路由图全面更新：phase boundary tree、新 skill 入口、/handoff 收紧、/compact 默认 |
| `skills/engineering/prototype.md` | 🟡 | LOGIC 分支从 TUI 变 HTML demo + walkthrough tab 系统 |
| `skills/productivity/grill-me.md` | 🟡 | 重构为独立工具（去 handoff 链绑定）；但 SKILL.md 正文未变，只有 ask-matt 中的描述变了 |
| `system/installation.md` | 🟡 | 安装故事从三条路径收束为一条（官方 marketplace） |
| `skills/engineering/diagnosing-bugs.md` | 🟢 | secret 脱敏——小补丁，行为补充 |
| `system/design-philosophy.md` | 🟢 | cache 引导词、writing-for-agents 哲学——若覆盖到则需更新术语 |
| `system/skill-anatomy.md` | 🟢 | SKILL-MECHANICS.md 成为 writing-for-agents 的组成部分 |
| 已删除 skill 的解读 | 🟢 | 本来就没有（deprecated/personal/in-progress 不覆盖）；无损失 |

## 对 `_faq_on_digest/` 的影响

| FAQ 条目 | 影响程度 | 说明 |
|---|---|---|
| 04 正确的安装方式 | 🔴 | 安装故事已收束为一条（官方 marketplace），旧答案的三条路径已过时 |
| 01 如何只安装部分 skill | 🟡 | personal bucket 已删除、deprecated 清掉 4 个——部分安装的动机减弱 |
| 02 太多 skill 会过载吗 | 🟢 | 结论更成立了——上游主动删了 7 个 skill |
| 05 严肃工程师的完整安装 | 🟡 | plugin version 自动同步意味着更新更可靠 |
| 03 skill 需要特殊配置吗 | 🟢 | 结论仍成立；writing-for-agents 取代 writing-great-skills 作为写作参考 |

## 优先级建议

1. **第一优先**: 新增 `wizard.md`、`to-questionnaire.md`、`wait-what.md`；重命名并重写 `writing-great-skills.md`→`writing-for-agents.md`；重写 `grilling.md`；更新 `ask-matt.md` 路由图——这 6 个是用户直接可感知的新能力或行为变更
2. **第二优先**: 更新 `prototype.md`（HTML demo）、`installation.md`（收束安装故事）、FAQ 04；检查 `grill-me.md` 是否需同步描述
3. **可选**: `diagnosing-bugs.md` 补脱敏段落；`design-philosophy.md` 术语对齐（cache 引导词、writing-for-agents）；FAQ 01/05 补注
