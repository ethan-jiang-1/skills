# A

**装 3 个就够了：`grill-me` + `grilling` + `ask-matt`。其余按需随用随装。**

```bash
cp -r skills/productivity/grill-me ~/.claude/skills/grill-me
cp -r skills/productivity/grilling ~/.claude/skills/grilling
cp -r skills/engineering/ask-matt ~/.claude/skills/ask-matt
```

为什么这 3 个：

- **`grill-me` + `grilling`** — 最常用的入口。任何想法、计划、设计，`/grill-me` 开始面试。这两个是最先会被用到的 skill。
- **`ask-matt`** — 动态路由器。遇到任何其他情况，`/ask-matt`，它告诉你去哪个 skill。你不需要记住 20 个 skill 的名字和用途。

如果 `ask-matt` 指到一个你没装的 skill——当场 `cp -r` 那个目录过去，几秒钟的事。这套体系的设计意图就是**按需发现，不是全量预装**。`ask-matt` 是 router pattern 的典范——一个 user-invoked skill 解决所有 cognitive load。
