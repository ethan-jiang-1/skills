# Q: symlink 和直接 cp 目录有什么区别？哪个好？

**日常使用没区别。Claude Code 不区分 symlink 和真实目录。**

它启动时扫描 `~/.claude/skills/`，找到所有含 `SKILL.md` 的子目录。这个目录是 symlink 还是 `cp` 过来的——它不关心。

## 什么时候用 symlink

```bash
ln -s /Users/you/skills/skills/engineering/tdd ~/.claude/skills/tdd
```

- **优点**：`git pull` 之后 skill 自动更新，不用重新操作
- **优点**：一眼能看出 skill 的来源（`ls -l` 能看到目标路径）
- **缺点**：原 repo 删了或移动了，symlink 就断了

**适合**：你维护着 skill repo 的 clone，会持续更新。

## 什么时候用 cp

```bash
cp -r /Users/you/skills/skills/engineering/tdd ~/.claude/skills/tdd
```

- **优点**：原 repo 删了不影响，skill 独立存在
- **优点**：可以修改拷出来的 skill（定制化），不影响原 repo
- **缺点**：原 repo 更新了，拷出来的不会自动更新。要手动重新拷。

**适合**：你不打算维护 skill repo，或者想修改 skill 内容。

## installer 用的是哪种

`npx skills@latest add` 用的是 symlink。它把 repo clone 到本地某个位置，然后在 `~/.claude/skills/` 创建指向 repo 内 skill 目录的 symlink。

## 为什么这么简单

因为这整套"安装"的概念在这里被刻意简化了。没有包管理器、没有版本锁定、没有依赖解析——就是"把正确的文件放在正确的位置"。symlink 和 cp 都是"把正确的文件放在正确的位置"，只是"正确的位置"是一个路径还是一个文件内容的区别。
