# Codex / Claude Code 全局 skill 清理入口

把这个目录交给 coding agent 时，从本文件开始。它适用于任何项目现有的 skill 布局，不假设项目原本使用过哪一种安装方式。

## 读取顺序

1. 先读[通用手工清理手册](./repair-codex-and-claude-code-skills.md)，并以当前文件系统建立 scope map。不要把案例目录当成当前项目的目录清单。
2. [本机全局安装与更新策略](./personal-global-setup.md)记录当前全局层的既定形态与更新程序；修复后的目标状态应与它一致（canonical 实体 + symlink 入口，无 local copy）。
3. 只有需要理解 Codex、Claude Code 或 ``skills@1.5.22` 时代的已核实行为（现行策略按 `skills@1.7.0` 核实，见 personal-global-setup.md）时，再读[安装器与运行时调查](./skills-installation-research.md)。它的目标项目内容是初始快照，不是可复制的路径方案。
4. [直接回答](./answer.md)解释三种分发方式和更新背景；它不是修复步骤的替代品。

## 工作目标

- 全局 canonical（`~/.agents/skills/<name>`，由官方 skills CLI 所有）是每个共享 skill 的唯一物理 owner（见[本机策略](./personal-global-setup.md)）。
- 任意项目根、子目录、nested checkout、worktree 和定制 root 中，不保留 shared skill 的 physical copy。
- 本地 entry 只有在实际 launcher 需要时才存在，并且必须 symlink 到全局 canonical source。
- 改名、已删除、deprecated、断链的旧 skill 从全局和所有 local scope 一并移走；不为旧名创建 alias。
- project / nested `skills-lock.json` 不得再把共享 skill 重新安装为 local copy。

## 完成标准

修复完成前，agent 必须完成所有实际启动目录的 scope map，处理每个发现的 root 与旧名，并让人按日常 Codex / Claude Code 启动方式进行人工验收。没有自动迁移脚本可运行；需要保留可回退的逐项备份和清晰的 Git diff。

## 范围

只处理 `.agents/skills/`、`.claude/skills/`、`.codex/skills/` 和启动器明确配置的 root。不要移动应用自己的 `skills/` 目录、public skill、fixture 或无关的 `SKILL.md`。
