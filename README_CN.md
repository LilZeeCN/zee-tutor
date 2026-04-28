# Zee-tutor——AI 驱动的 Wiki 学习系统

一个 [Claude Code](https://claude.ai/code) 技能，通过生成 **Wiki 知识库** 来教授任何学科——你直接阅读互相链接的 markdown 文件来学习，而不是通过冗长的 AI 对话。

[English](README.md)

> **核心理念**：你通过阅读 AI 生成的章节文件来学习，而不是和 AI 进行冗长的对话。遇到不懂的地方时问 AI，它会从章节内容中给你简短的解答。AI 负责生成高质量的教学内容、出测验题、记录学习进度。

## 目录

- [Zee-tutor 有什么不同？](#zee-tutor-有什么不同)
- [工作原理](#工作原理)
- [安装](#安装)
- [快速上手](#快速上手)
- [使用指南](#使用指南)
  - [三种模式](#三种模式)
  - [课程初始化](#课程初始化)
  - [生成章节](#生成章节)
  - [生成测验](#生成测验)
  - [生成实验](#生成实验)
  - [生成项目](#生成项目)
  - [答疑模式：提问](#答疑模式提问)
  - [复习模式：做测验](#复习模式做测验)
- [多会话工作流](#多会话工作流)
- [Wiki 目录结构参考](#wiki-目录结构参考)
- [参考文件](#参考文件)
- [章节质量标准](#章节质量标准)
- [常见问题](#常见问题)
- [贡献](#贡献)
- [许可证](#许可证)

## Zee-tutor 有什么不同？

传统的 AI 教学（如 `interactive-tutor` 模式）把一切塞进**一个漫长的对话**里。随着对话越来越长，问题就出现了：

- 上下文窗口被聊天记录塞满。AI 开始**忘记 skill 的系统提示和规则**。
- 它退化回通用 ChatGPT 行为——开始长篇大论地讲课，而不是生成结构化章节；忘记追踪进度；忽略格式规范。
- 你不得不反复提醒 AI「别讲课，生成章节就好」。

**Zee-tutor 通过把工作拆分到多个简短、角色明确的会话来彻底解决上下文膨胀问题：**

| 传统 AI 教学 | Zee-tutor |
|---|---|
| 一个漫长对话处理所有事情 | 多个简短、角色明确的会话 |
| 上下文膨胀 → AI 忘记规则 → 行为失控 | 短上下文 → AI 始终记住并遵循规则 |
| 你反复提醒「不要讲课」 | 每个会话职责明确，无需提醒 |
| 对话结束知识消失 | Wiki 文件永久保存，是你的知识库 |
| 临时拼凑，没有规划 | 完整教学大纲，含章节、测验、实验、项目 |

Wiki 是所有会话的**唯一真相源**。每个章节、测验、实验和项目都是你永久拥有的文件。

## 工作原理

```
my-course/              ← 每个课程一个文件夹
├── index.md            ← 所有页面的目录，含链接和摘要
├── log.md              ← 按时间顺序记录的活动日志
├── progress.md         ← 学习进度面板
├── syllabus.md         ← 完整的课程路线图
├── chapters/           ← 教学内容（学习的主材料）
│   ├── 01-variables.md
│   ├── 02-functions.md
│   └── ...
├── notes/              ← 测验结果
│   └── quiz-03-ownership.md
├── labs/               ← 小型动手实验（1-3 章范围）
│   └── lab-01-name-registry/
├── projects/           ← 大型综合项目（跨多章）
│   └── proj-01-mini-database/
└── refs/               ← 你提供的外部参考资料
```

1. **你说**「教我 Rust」或「开一门 Python 课程」
2. **Zee-tutor 问**几个问题：学科、目标、你的现有水平、语言
3. **Zee-tutor 生成** `syllabus.md`——完整的课程路线图，包含章节、实验和项目规划
4. **你按自己节奏阅读**生成的章节文件
5. **遇到不懂的**，提简短问题——Zee-tutor 从章节内容中给你解答
6. **Zee-tutor 生成**测验、实验和项目供你完成
7. **你的学习进度**记录在 `progress.md` 中，并支持间隔复习

## 安装

### 前置条件

- 已安装 [Claude Code](https://docs.anthropic.com/en/docs/claude-code)
- Git

### 方法一：一行命令（npx）

```bash
npx degit LilZeeCN/zee-tutor ~/.newmax/skills/Zee-tutor
```

### 方法二：手动安装

```bash
# 1. 克隆此仓库到 Claude Code 技能目录
git clone https://github.com/LilZeeCN/zee-tutor.git ~/.newmax/skills/Zee-tutor

# 2. 技能已就绪。开启新的 Claude Code 对话，说：
# "Use Zee-tutor. Teach me Rust."
```

### 方法三：通过 Claude Code 技能安装

如果你的 Claude Code 发行版支持技能安装：

```bash
# 直接从 GitHub 安装
claude skills install LilZeeCN/zee-tutor
```

### 验证安装

开启新的 Claude Code 对话，输入：

```text
Use Zee-tutor. Course folder: ./test-course.
You are the Course Builder conversation.
Generate a syllabus for a short Python course.
```

如果它回应并询问你关于课程主题和学习目标的问题，说明技能安装正确。

## 快速上手

### 你的第一门课（3 分钟）

1. 开启一个 Claude Code 对话
2. 说：**「Use Zee-tutor. Teach me Rust.」**
3. 回答 Zee-tutor 的问题：你的目标是什么？你已经掌握了什么？用什么语言？
4. Zee-tutor 生成 `syllabus.md` 和第一章
5. **阅读第一章**（在你的课程文件夹中）
6. 说 **「Next chapter」** 继续

### 对话模板

为获得最佳体验，请用以下模板开启对话：

**课程构建**（生成内容）：
```text
Use Zee-tutor. Course folder: ./my-course.
You are the Course Builder conversation.
Generate the next chapter according to syllabus.md.
Read syllabus.md and the previous chapter first.
Update index.md and log.md after writing.
Do not answer unrelated conceptual questions in this conversation.
```

**章节答疑**（提问）：
```text
Use Zee-tutor. Course folder: ./my-course.
You are a Chapter Clarification conversation.
Target chapter: chapters/03-ownership.md.
Read only this chapter and necessary prerequisite chapters.
Answer my questions concisely from the chapter.
If the chapter is unclear, suggest a revision instead of giving a long lecture.
```

**实验/项目辅导**（做练习时求助）：
```text
Use Zee-tutor. Course folder: ./my-course.
You are a Lab/Project Coaching conversation.
Target: labs/lab-01-name-registry/README.md.
Read the README and referenced chapters.
Help me reason and debug, but do not reveal the full solution unless I explicitly ask.
```

## 使用指南

### 三种模式

Zee-tutor 有三种模式。它会根据上下文自动检测合适的模式——你无需手动指定。

| 模式 | 触发方式 | 做什么 |
|---|---|---|
| **生成** | 「教我 X」「下一章」「出个测验」 | 创建 Wiki 内容：章节、测验、实验、项目 |
| **答疑** | 「我不理解 X」「为什么会这样？」 | 从章节内容中回答问题（简短，1-3 轮交互） |
| **复习** | 「考我」「提交测验答案」 | 运行测验、评判答案、追踪进度 |

### 课程初始化

当你第一次说「教我 X」时，Zee-tutor 会询问：

1. **学科**——你想学什么？
2. **目标类型**——应试 / 理解原理 / 工程实践 / 均衡
3. **现有基础**——零基础 / 有接触 / 中级 / 高级
4. **语言**——默认匹配你的语言（支持中文生成所有内容）

然后生成 `syllabus.md`，包含：
- 完整的章节列表，含标题、描述和顺序
- 每章引入的关键概念
- 实验安排（在哪些章节之后）
- 项目安排（在哪些章节组之后）

教学大纲生成后，立即生成第一章。

### 生成章节

```text
# 在课程构建对话中：
下一章
# 或
生成第 5 章
```

Zee-tutor 将会：
1. 阅读 `syllabus.md` 获取章节计划
2. 阅读上一章以保证连贯性
3. 按照章节格式规范撰写新章节
4. 更新 `index.md` 和 `log.md`
5. 告知你本章之后是否有实验或项目安排

**一次一章**——Zee-tutor 从不在单轮中生成多章，确保质量优先于速度。

### 生成测验

```text
考我第 3 章
# 或
为第 3 章生成测验
```

在 `notes/quiz-03-topic.md` 中创建一个 5 题测验，包含：
- 混合题型（概念题、读代码题、写代码题、调试题、对比题）
- 题目设计旨在测试理解而非记忆
- 至少 1 题针对章节中的常见错误

### 生成实验

```text
为第 3 章生成实验
```

创建实验目录，包含：
- `README.md`——说明、要求、渐进式提示
- `starter/`——起始代码（可编译但不完整）
- 初始会失败的测试，完成实验后通过
- `solution/` 仅在你明确要求时生成

### 生成项目

```text
在第 6 章之后生成项目
```

创建跨章节综合项目，包含：
- 架构概览和设计决策
- 3-5 个顺序里程碑（每个都可构建/可测试）
- 起始脚手架、测试和扩展目标

### 答疑模式：提问

当你在阅读章节时遇到困难：

```text
我不理解为什么 Rust 要移动值而不是复制它们
```

Zee-tutor 将会：
1. 只阅读相关章节
2. 从章节内容中简洁回答
3. 引用具体小节
4. 保持简短——大多数答疑在 1-3 轮交互内解决

如果章节的解释本身不清楚，Zee-tutor 会提议**修订该部分**，而不是给你一大段聊天式讲解。

### 复习模式：做测验

```text
考我第 3 章
```

Zee-tutor 将会：
1. 逐题呈现
2. 等你的答案再显示下一题
3. 评判每个答案：正确 / 部分正确 / 错误
4. 为每个答案写一句评语
5. 将结果记录到测验文件和 `progress.md`
6. 设置间隔复习提醒：得分 < 5/5 的测验，7 天后复习

## 多会话工作流

这是 Zee-tutor 的关键设计理念：**一个课程文件夹，多个聚焦的对话。**

不要在一个漫长对话中做所有事情。而是：

| 会话类型 | 用途 | 规则 |
|---|---|---|
| **课程构建** | 生成教学大纲、章节、实验、项目 | 不要被拉去长篇解释 |
| **章节答疑** | 针对特定章节提问 | 只阅读相关章节，不修改 Wiki 文件 |
| **实验/项目辅导** | 做练习时求助 | 帮助推理，不要直接给出答案（除非你明确要求） |

## Wiki 目录结构参考

### index.md

内容目录。每个页面都有一个条目，包含链接、摘要和日期：

```markdown
## 章节
- [03. 所有权](chapters/03-ownership.md) —— Rust 的所有权模型。*2026-04-21*

## 笔记
- [测验：所有权](notes/quiz-03-ownership.md) —— 得分：4/5。*2026-04-21*

## 实验
- [实验 1：姓名注册表](labs/lab-01-name-registry/README.md) —— 所有权的实践。*2026-04-22*

## 项目
- [项目 1：迷你数据库](projects/proj-01-mini-database/README.md) —— 第 1-6 章。*2026-04-25*
```

### log.md

按时间顺序记录的活动日志：

```markdown
- 2026-04-21 —— 生成 syllabus.md（规划 12 章）
- 2026-04-21 —— 生成 chapters/03-ownership.md
- 2026-04-21 —— 生成 notes/quiz-03-ownership.md
- 2026-04-21 —— 完成测验：03-ownership —— 4/5
```

### progress.md

学习进度面板：

```markdown
# 学习进度面板
- 课程：Rust 基础
- 目标：工程实践
- 已完成章节：3/12

## 章节状态
| 章 | 主题 | 已读 | 测验 | 得分 | 下次复习 |
|----|------|------|------|------|----------|
| 01 | 变量 | ✅ | ✅ | 5/5 | — |
| 02 | 函数 | ✅ | ✅ | 3/5 | 2026-04-28 |
| 03 | 所有权 | ✅ | ✅ | 4/5 | 2026-04-28 |

## 需要复习的概念
- 第 2 章：闭包作为参数（Q4 得分 ⚠️）
- 第 3 章：为什么移动 ≠ 内存重定位（Q3 得分 ⚠️）
```

## 参考文件

`refs/` 目录包含 Zee-tutor 生成内容时遵循的格式规范：

| 文件 | 用途 |
|---|---|
| `refs/chapter-format.md` | 章节结构：前置元数据、开篇钩子、思考暂停点、常见错误、关键要点 |
| `refs/quiz-format.md` | 测验结构：5 道题、混合题型、评判格式 |
| `refs/lab-format.md` | 实验结构：README、起始代码、测试、提示、扩展目标 |
| `refs/project-format.md` | 项目结构：里程碑、架构、设计决策 |
| `refs/assignment-quality.md` | 质量门禁：连贯性检查、TODO 设计、可发布性检查、评审协议 |
| `refs/examples/chapter-example.md` | 示例：一个完整的 Rust 所有权章节 |
| `refs/examples/quiz-example.md` | 示例：一份已评判的完整测验 |
| `refs/examples/lab-example.md` | 示例：姓名注册表实验的 README |
| `refs/examples/project-example.md` | 示例：迷你 KV 存储项目的 README |

你可以自定义这些参考文件来改变 Zee-tutor 生成内容的方式，以适应你的特定需求。

## 章节质量标准

Zee-tutor 生成的每章都遵循严格的质量规则：

1. **500-900 行**的实质性内容——深度优先于简洁
2. **示例先于定义**——先展示效果，再解释原理
3. **每个 H2 节一个概念**——绝不在一个标题下混入两个概念
4. **每章 2-4 个思考暂停点**——引导特定推理链的苏格拉底式暂停
5. **代码示例必须可运行**——不使用 `...` 省略
6. **思维过程外显化**——关键代码之前，展示推理链：问题 → 心智模型 → 决策
7. **逐行解析**——关键代码块后使用编号列表（①②③）
8. **对比论证**——每章至少 2 处：「为什么用这个方案，不用那个？」
9. **模式提炼**——每章至少 1 个可复用的思维规则
10. **编码陷阱**——真实的代码错误及其症状和修复，而非仅仅是概念性误解
11. **交叉引用**——通过 `[[wiki-links]]` 连接前置章节和后续章节
12. **深度随目标自适应**——应试侧重定义和边界情况，理解原理侧重直觉，工程实践侧重真实代码和取舍

## 常见问题

### 这和直接问 ChatGPT 教我有什么不同？

三个关键区别：
1. **持久化产出。**你得到的是永远归你所有的文件，而不是一个你永远不会回看的聊天记录。
2. **结构化课程。**完整的教学大纲，含规划的章节、实验和项目——而非临时拼凑的回应。
3. **多会话设计。**你用不同的聚焦会话分别做构建、提问和练习，避免上下文污染。

### 我能学任何学科吗？

Zee-tutor 最适合基于文本学习效果好的学科：编程语言、计算机科学、数学、系统设计、学术科目。不太适合纯身体技能（体育、乐器）或需要大量视觉/听觉反馈的科目。

### Zee-tutor 适合初学者吗？

非常适合。它的第一个问题就是问你的现有水平。对初学者，章节会包含更多基础解释。对有基础的学习者，它会跳过大白话，深入更深层次。

### 我能用中文获取内容吗？

可以。Zee-tutor 会自动检测你的语言，或在设置时询问。所有生成的内容——章节、测验、实验、项目——都会使用你选择的语言。代码标识符和不可翻译的技术术语保持英文。

### 如果章节的解释不清楚怎么办？

切换到章节答疑会话，指出具体小节。Zee-tutor 会修订章节文件中的那部分，这样未来的读者（包括未来的你）也能从修正中受益。

### 我能自定义教学风格吗？

可以。`refs/` 文件定义了所有格式规则。编辑它们来改变章节结构、测验设计、实验要求或质量标准。例如，如果你喜欢更短的章节，调整章节格式规范即可。

### 如何在多个会话中使用同一门课程？

课程文件夹就是你的共享记忆。用对话模板开启新会话，指向同一个课程文件夹。Zee-tutor 会阅读 Wiki 文件来了解你的完整情况。

### 这个技能支持哪些平台？

Zee-tutor 是 Claude Code 技能。它适用于 Claude Code 运行的所有平台：CLI（macOS/Linux/Windows）、VS Code 扩展、JetBrains 扩展。

## 贡献

欢迎贡献！以下领域尤其需要帮助：

- **参考文件**——改进格式规范和示例
- **语言支持**——翻译和本地化
- **新作业类型**——超越实验和项目的创新形式
- **质量改进**——边界情况、更好的题目设计模式

### 如何贡献

1. Fork 此仓库
2. 创建功能分支
3. 做出你的修改
4. 提交带有清晰描述的 Pull Request

### 问题反馈

发现了问题？请包含：
- 你使用的提示词
- Zee-tutor 生成了什么
- 你期望的结果是什么

## 许可证

MIT 许可证——详见 [LICENSE](LICENSE) 文件。
