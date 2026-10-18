# wait-what

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/productivity/wait-what/SKILL.md)

## 一句话

**啰嗦灭火器**——当 agent 的消息没传达清楚时，让它用简洁英语和项目的 ubiquitous language 重新表达。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：无
- 在任何 skill 内部、任何会话中途随时可以触发。事后纠正——不需要预先配置。

## 核心机制

整个 skill 就是一段极短的 prompt：

> Wait, I don't understand where you've got to here. Re-pitch that: give me a little bit of context, talk in ASD-STE100 Simplified Technical English, and use the ubiquitous language from `GLOSSARY.md` (follow `GLOSSARY-MAP.md` to the right one if the repo has more than one).

三个指令：

1. **Re-pitch with context**：agent 重新表达刚才的内容，加上用户说自己缺了的上下文——不是重新开始，是填补缺口。
2. **ASD-STE100 Simplified Technical English**：用受控词汇和简单句式——砍掉 jargon、嵌套从句、过于抽象的表达。
3. **Use ubiquitous language**：用项目 `GLOSSARY.md` 里的术语——而不是 agent 自己发明的同义词。仓库有多个 GLOSSARY.md 时按根目录 `GLOSSARY-MAP.md` 找到正确的那个（2026-09 #904 修复的 bug：多上下文仓库此前可能读错文件）。

## 设计意图

`wait-what` 解决的是 agent 沟通中一个常见但之前没有正式应对的失败模式：**agent 说的话在它的 context 里完全合理，但人没跟上**。agent 不知道自己没被理解——它觉得刚才说的很清楚。人需要一条命令来触发"重说一遍，这次按我的理解方式来"。

`wait-what` 是事后纠正。`/grill-with-docs` 是事前预防——因为早早就共享语言了，jargon 从一开始就没有机会出现。两者互补：事前预防更好，但事后纠正必须有。

它被设计为 user-invoked——只有人知道"我没跟上"。agent 不应该自己决定重新表达（那会导致无限循环）。

## 依赖关系

- **依赖**：`GLOSSARY.md`（项目的 ubiquitous language——如果没有，agent 就只用简易英语）
- **被依赖**：无
- **独立可用**：是。拷出去就能用。

## 关键洞察

1. **它是整个体系里最短的 skill 之一——但解决了一个真实且普遍的问题**。几乎每次 agent 会话都会出现至少一次"没跟上"的时刻。之前没有标准应对。
2. **user-invoked 是正确的选择**。agent 不能自己判断"我刚才没表达清楚"——那需要人类反馈。人触发这个 skill，agent 执行它。
3. **ASD-STE100 是一个巧妙的选择**。它不是"写得更简单"这种模糊指令——它是航空业用了几十年的受控语言规范，模型预训练中有大量先验。一个词抵得上一段解释。
