# spec 和决定越堆越多，context 会腐化、方向会漂移：这套 skill 有没有机理上的预防，我该注意什么？

> [FAQ 首页](../README.md) · [直接回答](./answer.md)

## 问题要解决什么

场景是滚动式的敏捷迭代：一个东西先按一个方向开头，做下去之后隔一阵子又换方向，整个项目在多次迭代里反复摆动，同时 spec、ticket、ADR、handoff 在持续累积。小任务用这套 skill 没有问题，思路也是连贯的；出问题的是累积本身：

- **context 腐化**：过期或重复的信息留在会话窗口、steering 文件或 artifact 里，越读越慢，也越读越偏。
- **方向漂移**：代码、术语、决定和目标各自往前走，没有人和最初的方向对账。于是"哪份 spec 还算数、谁宣布它作废"没人管。

本问题只处理机制与用法：这套体系对这两类腐烂有没有机理层面的预防，以及在这个节奏里使用时要注意什么。

它不评估具体 harness 的窗口大小或 token 数字（那随模型和版本变化），也不重复安装面的讨论：装很多 skill 会不会挤占 context 是 [02](../02_will-too-many-skills-overload-context/answer.md) 的问题，那管的是**常驻成本**；本问题管的是**工作过程中累积的状态**。

这里的"skill"指 Matt Pocock 的 agent 技能体系（以斜杠命令调用、或由模型按描述自动调用的 SKILL.md 技能，分 engineering 与 productivity 两组）。默认你已经在用它们，因此不重复 09、10 的安装前提，装法见 [04](../04_the-correct-way-to-install/answer.md) 与 [06](../06_how-to-update-global-and-project-skills/answer.md)。

相关但不属于本问题：需求怎么摸清是 [09](../09_skills-for-requirements-engineering-of-agent-apps/answer.md)，做完怎么验收是 [10](../10_skills-for-accepting-and-evaluating-ai-built-software/answer.md)。

本目录四个文件按需取用：[主回答](./answer.md) 给结论与总图（三个位置、一个横切、一个缺口）；[机制详解](./mechanisms.md) 把每条规则落到具体文件与行号；[没有主人的那一格](./the-gap.md) 给实测出的缺口、对比证据与你要补的动作；[用法清单](./playbook.md) 给九个可以照做的动作，附按症状查的速查表。各页自包含，术语在首次出现处就地解释。
