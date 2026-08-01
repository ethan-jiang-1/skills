# Skills 体系解读

这是对 [mattpocock/skills](https://github.com/mattpocock/skills) 项目的个人深度解读。原始项目是一套面向 Claude Code（及其他 agent harness）的 skill 集合，由 Matt Pocock 维护。

## 为什么做这个解读

读每个 `SKILL.md` 的表面文字很容易，但要理解**为什么这样设计**、**skill 之间怎么协作**、**整个体系的设计哲学是什么**，需要更深一层的消化。这个目录就是消化后的产物。

## 目录结构

```
_digest/
├── system/          ← 系统机制：安装、调用、架构
├── skills/          ← 逐 skill 深度解读（按 bucket 镜像）
│   ├── productivity/
│   └── engineering/
├── patterns/        ← 跨 skill 的反复出现的设计模式
│   ├── README.md    ← 可视化阅读入口
│   └── figures/     ← 可编辑的 SVG 概念图
└── _change_log/     ← 上游同步记录：每次同步改了什么、影响哪些解读
```

## 阅读路径

- **想理解这个体系怎么运转** → 从 `system/installation.md` 开始，然后读 `system/invocation-model.md`
- **想深入某个 skill** → 直接进 `skills/<bucket>/<name>.md`
- **想理解设计手法** → 从 [`patterns/README.md`](./patterns/README.md) 的视觉总览进入，再按问题选择模式页

## 姊妹目录

`_faq_on_digest/` — 基于这些解读产生的 FAQ，问答形式。

`_digest/_change_log/` — 上游同步记录。每次从 [mattpocock/skills](https://github.com/mattpocock/skills) 同步后，记录改了什么、对 `_digest/` 和 `_faq_on_digest/` 的影响，以及更新优先级。见 [`_change_log/README.md`](./_change_log/README.md)。
