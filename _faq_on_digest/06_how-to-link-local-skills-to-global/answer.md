# 怎样把旧项目的本地 skill 迁移到全局链接层？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [`scripts/link-skills.sh`](../../scripts/link-skills.sh)

## 直接回答

这是本仓库维护者的本地开发流程，不是 plugin 或 `npx skills` 的替代品。先用 [`scripts/link-skills.sh`](../../scripts/link-skills.sh) 建立并刷新本机的全局 symlink 层，再从**要迁移的项目根目录**运行迁移脚本的 dry run：

```bash
bash <skills-repo>/_faq_on_digest/06_how-to-link-local-skills-to-global/migrate-project-skills.sh --dry-run
```

逐行确认输出无误后，才运行：

```bash
bash <skills-repo>/_faq_on_digest/06_how-to-link-local-skills-to-global/migrate-project-skills.sh --apply
```

`<skills-repo>` 是本仓库 checkout 的绝对路径，例如 `/Users/bowhead/grillme-skills`。

## 运行前必须满足的条件

1. `~/.agents/skills/ask-matt` 能解析回这个仓库的 checkout，且全局层已由 `scripts/link-skills.sh` 刷新。
2. checkout 不是 shallow clone，因为脚本需要完整 Git 历史识别旧名称。
3. 当前工作目录确实是单个要迁移的项目根目录。
4. 项目若有与当前或历史 skill 同名的自定义目录，先改名、移走或备份它们。

最后一点最重要：脚本能按名字识别仓库能力，不能从一个普通目录可靠地判断最初是谁写的。

## 脚本实际会做什么

迁移脚本会从全局 checkout 动态得出两份清单：

- 当前所有非 deprecated skill；
- Git 历史中出现、但不再属于当前清单的旧名称。

它只检查当前项目中已经存在的 `.claude/skills`、`.agents/skills` 和 `.codex/skills` 目录。对于每一个这样的目录，它会：

1. 为每个当前 skill 建立或替换为指向 `~/.agents/skills/<name>` 的 symlink；
2. 删除匹配历史旧名称的条目；
3. 跳过整个目录本身已经是 symlink 的情况；
4. 不触碰不属于当前或历史名称集合的其他条目。

这也意味着它会把当前完整的非 deprecated 本地集合补齐到每个现有项目目录，不只是替换已经存在的那几个副本。

## 风险边界

`--apply` 会对命名匹配的本地目录执行替换或删除，不会创建备份。dry run 不是形式步骤，而是用来发现同名自定义 skill 的保护栏。对项目希望长期自行定制的 skill，不要迁移到这一层，继续使用项目拥有的 `npx skills` 副本更合适。

脚本本身的语法已保持可独立检查：

```bash
bash -n <skills-repo>/_faq_on_digest/06_how-to-link-local-skills-to-global/migrate-project-skills.sh
```

一般使用者应回到 [04：正确安装方式](../04_the-correct-way-to-install/answer.md)，而不是使用这个维护者脚本。
