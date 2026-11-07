# teach

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/productivity/teach/SKILL.md)

## 一句话

把当前目录变成一个**状态化教学工作空间**，通过多 session 的课程、参考文档和学习记录来教授一个主题。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：可选（`argument-hint: "What would you like to learn about?"`）——用户想学什么

## 核心机制

`teach` 在**运行 `/teach` 的目录**建立一个结构化的教学空间。工作区路径（`./lessons/`、`./reference/` 等）都从这个目录解析，只有 `*-FORMAT.md` 链接指向 skill 自己的目录（2026-10 v1.3.2，#1183）——这样 skill 安装目录不会被学习材料写脏。

```
./
├── MISSION.md           ← 为什么学这个（教学目标）
├── RESOURCES.md         ← 高质量外部资源清单
├── NOTES.md             ← 用户偏好和备忘
├── lessons/             ← 核心产出：自包含的 HTML 课程
│   └── 0001-<name>.html
├── learning-records/    ← 学习记录（类似 ADR）
│   └── 0001-<name>.md
├── reference/           ← 速查参考（cheat sheet、glossary）
│   └── *.html
└── assets/              ← 跨课程复用的组件（样式、quiz widget、模拟器）
    └── *.css, *.js, ...
```

教学哲学基于三个认知科学概念：
- **Fluency vs Storage Strength**：流畅感（当下能回忆）≠ 持久记忆。用 retrieval practice、spacing、interleaving 来建立真正的 storage strength。
- **Zone of Proximal Development**：每次课程在"刚好够挑战"的区间。读 `learning-records` 来判断用户当前水平。
- **Knowledge → Skills → Wisdom**：知识来自高质量资源 → 技能通过交互式练习获得 → **智慧来自真实世界的社区实践**。当用户的问题需要智慧时，默认姿态是尝试回答，但最终**委托给社区**——论坛、subreddit、线下课、兴趣小组。去找高信誉的社区让用户加入；用户明确不想加入就尊重。
- **Reference Documents**：写课程时同时写参考文档——课程的压缩精华，跨课程复用的原始知识单元。**课程很少被回头复习，参考文档会被**。glossary 是"essential"的，每节课都要遵守。
- **Quiz 不能泄露答案**：每个选项的字数和字符数保持一致是基线；2026-10（#1183）又要求正确答案的位置在多题之间随机，格式和顺序都不能成为线索。

## 设计意图

`teach` 和 `handoff` 解决的是同一个根本问题：**agent 状态如何在 session 之间持久化**。但 `teach` 的方向不同——不是交接给另一个 agent，而是**持续服务同一个学习者**。

关键设计选择：
- **MISSION.md 优先**：在写任何课程之前，先搞清楚用户为什么学。没有明确使命的教是空洞的。
- **课程是 HTML**：不是 markdown。因为课程需要漂亮的排版、交互式 quiz、模拟器等——用户会反复回来复习。
- **assets/ 复用**：不重复造轮子。样式表是第一个 asset，之后每门课共享。**写课之前先读 `assets/`，从已有的组件开始搭——复用是默认，不是例外。**
- **不信任参数知识**：明确要求从外部高质量资源获取知识，而不是依赖模型的训练数据。
- **Glossary 只加"用户已经理解"的术语**（这条规则写在 `GLOSSARY-FORMAT.md` 里，而 `SKILL.md` 已不再链接该文件，需要显式索取）——它是压缩知识的记录，不是用户来查的字典。刚介绍过的概念先别收进去，等用户能正确使用再提升。**Coverage is not learning**：只是讲过的内容不算学习记录，要等证据（练习、应用）出现。

## 依赖关系

- **依赖**：`SKILL.md` 链接的 3 个 format 文件（`MISSION-FORMAT.md`、`RESOURCES-FORMAT.md`、`LEARNING-RECORD-FORMAT.md`）——这些是 disclosed reference，在 skill 目录内。目录里另有 `GLOSSARY-FORMAT.md`，但 `SKILL.md` 已不再链接它（上游 issue #559），要术语表格式得显式索取。
- **被依赖**：无。
- **独立可用**：是。整个 skill 目录拷出去就能用。

## 关键洞察

1. **这是一个"元 skill"——它不是教某个具体主题，而是定义了一套教学方法论**。任何主题都可以套进这个框架。它和 `writing-for-agents`（定义怎么写 skill）在同一个抽象层次。
2. **Fluency vs Storage Strength 的区分是整个教学设计的基础**。很多 AI 教学工具追求"当下看起来很懂"，但 `teach` 追求的是长期保留。这个区分来自认知心理学（Bjork 的研究），不是 AI 领域的概念——说明这个 skill 的设计者引入了外部学科的成熟理论。
3. **zone of proximal development 的实现方式很务实**：通过读 `learning-records` 来判断。不是靠模型猜测用户的水平，而是靠积累的记录——又一次体现了"状态持久化"这个核心主题。
