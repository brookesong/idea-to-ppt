---
name: idea-to-ppt
description: "将一个想法或需求，通过多 Agent 协作流水线，自动完成：拆解分析 → 方案撰写 → HTML 演示稿生成。适用场景：领导给了一个想法需要落地成方案和 PPT、需要快速产出提案演示文稿、从模糊需求到结构化交付物的全流程自动化。"
---

# Idea → PPT 流水线

三阶段 Agent 协作，将模糊想法变成可演示的交付物。

## 流程

```
输入（想法/需求）
  ↓
Stage 1: 拆解 Agent — 结构化分析，输出任务清单
  ↓
Stage 2: 方案 Agent — 撰写详细方案文档
  ↓
Stage 3: PPT Agent — 生成 HTML 演示稿
  ↓
输出：方案文档 + 可直接打开的 HTML 演示稿
```

## 使用方式

用户提供想法后，Orchestrator 按顺序 spawn 三个 sub-agent：

### Stage 1: 拆解

```
sessions_spawn:
  task: 读取 references/stage1-decompose.md 获取指引。
        分析以下想法，输出结构化拆解到 {output_dir}/01-decompose.md：
        ---
        {用户的想法}
        ---
  mode: run
```

### Stage 2: 方案

```
sessions_spawn:
  task: 读取 references/stage2-proposal.md 获取指引。
        基于 {output_dir}/01-decompose.md 的拆解结果，
        撰写详细方案到 {output_dir}/02-proposal.md
  mode: run
```

### Stage 3: PPT

```
sessions_spawn:
  task: 读取 references/stage3-ppt.md 获取指引。
        基于 {output_dir}/02-proposal.md 的方案，
        生成 HTML 演示稿到 {output_dir}/03-presentation.html
  mode: run
```

### Stage 4: 转 PPTX（可选）

方案文档转为 .pptx 文件（需要 python-pptx）：

```bash
python3 scripts/md2pptx.py {output_dir}/02-proposal.md {output_dir}/presentation.pptx
```

## 输出目录

默认：`~/idea-to-ppt/{日期}-{简短标题}/`

```
01-decompose.md      — 结构化拆解
02-proposal.md       — 详细方案
03-presentation.html — 可直接浏览器打开的演示稿
```

## 注意事项

- 每个 stage 完成后检查产出物再进入下一阶段
- 如果某阶段输出质量不够，可以单独重跑该阶段
- 用户可以在任意阶段介入修改，再继续后续流程
