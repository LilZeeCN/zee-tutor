# Zee-tutor — AI-Powered Wiki-Based Learning System

A [Claude Code](https://claude.ai/code) skill that teaches any subject by generating a **wiki knowledge base** — interconnected markdown files you read directly, instead of learning through long AI dialogues.

[中文文档](README_CN.md)

> **核心理念**: 你通过阅读 AI 生成的章节文件来学习，而不是和 AI 进行冗长的对话。遇到不懂的地方时问 AI，它会从章节内容中给你简短的解答。AI 负责生成高质量的教学内容、出测验题、记录学习进度。

## Table of Contents

- [What Makes Zee-tutor Different?](#what-makes-zee-tutor-different)
- [How It Works](#how-it-works)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage Guide](#usage-guide)
  - [Three Modes](#three-modes)
  - [Course Initialization](#course-initialization)
  - [Generating Chapters](#generating-chapters)
  - [Generating Quizzes](#generating-quizzes)
  - [Generating Labs](#generating-labs)
  - [Generating Projects](#generating-projects)
  - [Clarify Mode: Asking Questions](#clarify-mode-asking-questions)
  - [Review Mode: Taking Quizzes](#review-mode-taking-quizzes)
- [Multi-Conversation Workflow](#multi-conversation-workflow)
- [Wiki Structure Reference](#wiki-structure-reference)
- [Reference Files](#reference-files)
- [Chapter Quality Standards](#chapter-quality-standards)
- [FAQ](#faq)
- [Contributing](#contributing)
- [License](#license)

## What Makes Zee-tutor Different?

Traditional AI tutoring (like the `interactive-tutor` pattern) runs everything in **one long conversation**. This breaks down as the conversation grows:

- The context window fills with chat history. The AI starts **forgetting the skill's system prompt and rules**.
- It reverts to generic ChatGPT behavior — giving long lectures instead of generating structured chapters, forgetting to track progress, ignoring format rules.
- You waste time reminding the AI "don't lecture me, just generate the chapter."

**Zee-tutor solves the context-bloat problem by splitting work across multiple short, role-specific conversations:**

| Traditional AI Tutor | Zee-tutor |
|---|---|
| One long conversation for everything | Multiple short, role-specific conversations |
| Context grows → AI forgets skill rules → goes off-script | Short context → AI always remembers and follows the rules |
| You remind AI "don't lecture me" repeatedly | Each session has a tight scope, no reminders needed |
| Knowledge vanishes when chat ends | Wiki files persist as your permanent knowledge base |
| Ad-hoc, unplanned teaching | Full syllabus with planned chapters, quizzes, labs, projects |

The wiki is the **single source of truth** across all conversations. Every chapter, quiz, lab, and project is a file you own forever.

## How It Works

```
my-course/              ← One folder per course you're learning
├── index.md            ← Catalog of all pages with links + summaries
├── log.md              ← Chronological activity log
├── progress.md         ← Your learning progress dashboard
├── syllabus.md         ← Full course roadmap
├── chapters/           ← Teaching content (THE learning material)
│   ├── 01-variables.md
│   ├── 02-functions.md
│   └── ...
├── notes/              ← Quiz results
│   └── quiz-03-ownership.md
├── labs/               ← Small hands-on exercises (1-3 chapters)
│   └── lab-01-name-registry/
├── projects/           ← Larger integrative projects (cross-chapter)
│   └── proj-01-mini-database/
└── refs/               ← External references you provide
```

1. **You say** "teach me Rust" or "start a course on Python"
2. **Zee-tutor asks** a few questions: subject, goal, your current level, language
3. **Zee-tutor generates** `syllabus.md` — a full course roadmap with chapters, labs, and projects
4. **You read** the generated chapter files at your own pace
5. **When stuck**, you ask a short question — Zee-tutor answers from the chapter content
6. **Zee-tutor generates** quizzes, labs, and projects that you complete
7. **Your progress** is tracked in `progress.md` with spaced repetition

## Installation

### Prerequisites

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) installed
- Git

### Method 1: One-Liner (npx)

```bash
npx degit LilZeeCN/zee-tutor ~/.newmax/skills/Zee-tutor
```

### Method 2: Manual Install

```bash
# 1. Clone this repository to your Claude Code skills directory
git clone https://github.com/LilZeeCN/zee-tutor.git ~/.newmax/skills/Zee-tutor

# 2. The skill is now available. Start a new Claude Code conversation and say:
# "Use Zee-tutor. Teach me Rust."
```

### Method 3: Via Claude Code Skill Install

If your Claude Code distribution supports skill installation:

```bash
# Install directly from GitHub
claude skills install LilZeeCN/zee-tutor
```

### Verify Installation

Start a new conversation with Claude Code and type:

```text
Use Zee-tutor. Course folder: ./test-course.
You are the Course Builder conversation.
Generate a syllabus for a short Python course.
```

If it responds by asking you questions about the course subject and your goals, the skill is installed correctly.

## Quick Start

### Your First Course (3 minutes)

1. Start a Claude Code conversation
2. Say: **"Use Zee-tutor. Teach me Rust."**
3. Answer Zee-tutor's questions: what's your goal? what do you already know? what language?
4. Zee-tutor generates `syllabus.md` and Chapter 1
5. **Read Chapter 1** in your course folder
6. Say **"Next chapter"** to continue

### Conversation Templates

For the best experience, start conversations with one of these templates:

**Course Builder** (generate content):
```text
Use Zee-tutor. Course folder: ./my-course.
You are the Course Builder conversation.
Generate the next chapter according to syllabus.md.
Read syllabus.md and the previous chapter first.
Update index.md and log.md after writing.
Do not answer unrelated conceptual questions in this conversation.
```

**Chapter Clarification** (ask questions):
```text
Use Zee-tutor. Course folder: ./my-course.
You are a Chapter Clarification conversation.
Target chapter: chapters/03-ownership.md.
Read only this chapter and necessary prerequisite chapters.
Answer my questions concisely from the chapter.
If the chapter is unclear, suggest a revision instead of giving a long lecture.
```

**Lab/Project Coaching** (get help on exercises):
```text
Use Zee-tutor. Course folder: ./my-course.
You are a Lab/Project Coaching conversation.
Target: labs/lab-01-name-registry/README.md.
Read the README and referenced chapters.
Help me reason and debug, but do not reveal the full solution unless I explicitly ask.
```

## Usage Guide

### Three Modes

Zee-tutor has three modes. It detects the right mode from context — you don't need to specify which one.

| Mode | Trigger | What It Does |
|---|---|---|
| **GENERATE** | "Teach me X", "Next chapter", "Create a quiz" | Creates wiki content: chapters, quizzes, labs, projects |
| **CLARIFY** | "I don't understand X", "Why does this work?" | Answers questions from chapter content (short, 1-3 exchanges) |
| **REVIEW** | "Quiz me", submitting quiz answers | Runs quizzes, judges answers, tracks progress |

### Course Initialization

When you first say "teach me X", Zee-tutor asks:

1. **Subject** — what do you want to learn?
2. **Goal type** — exam / understanding / engineering / balanced
3. **Prior knowledge** — beginner / some exposure / intermediate / advanced
4. **Language** — default matches your language (Chinese supported for all generated content)

Then it generates `syllabus.md` with:
- Complete chapter list with titles, descriptions, and ordering
- Key concepts introduced per chapter
- Lab placement (after which chapters)
- Project placement (after which chapter groups)

Chapter 01 is generated immediately after the syllabus.

### Generating Chapters

```text
# In your Course Builder conversation:
Next chapter
# or
Generate chapter 5
```

Zee-tutor will:
1. Read `syllabus.md` for the chapter plan
2. Read the previous chapter for continuity
3. Write the new chapter following the chapter format specification
4. Update `index.md` and `log.md`
5. Tell you if a lab or project is planned after this chapter

**One chapter at a time** — Zee-tutor never generates multiple chapters in one turn, ensuring quality over speed.

### Generating Quizzes

```text
Quiz me on chapter 3
# or
Generate a quiz for chapter 3
```

Creates a 5-question quiz in `notes/quiz-03-topic.md` with:
- Mixed question types (concept, code-read, code-write, debug, compare)
- Questions designed to test understanding, not memorization
- At least 1 question targeting a Common Mistake from the chapter

### Generating Labs

```text
Generate lab for chapter 3
```

Creates a lab directory with:
- `README.md` — instructions, requirements, progressive hints
- `starter/` — starter code (compiles but incomplete)
- Tests that fail initially and pass when you complete the lab
- `solution/` generated only when you explicitly ask

### Generating Projects

```text
Generate project after chapter 6
```

Creates a multi-chapter integrative project with:
- Architecture overview and design decisions
- 3-5 sequential milestones (each buildable/testable)
- Starter scaffold, tests, and stretch goals

### Clarify Mode: Asking Questions

When you're reading a chapter and get stuck:

```text
I don't understand why Rust moves values instead of copying them
```

Zee-tutor will:
1. Read only the relevant chapter
2. Answer concisely from the chapter content
3. Reference specific sections
4. Keep it short — most clarifications resolve in 1-3 exchanges

If the chapter's explanation is unclear, Zee-tutor offers to **revise that section** instead of giving you a long chat lecture.

### Review Mode: Taking Quizzes

```text
Quiz me on chapter 3
```

Zee-tutor will:
1. Present questions one at a time
2. Wait for your answer before showing the next
3. Judge each answer: correct / partial / incorrect
4. Write a one-sentence note per answer
5. Record results to the quiz file and `progress.md`
6. Set a spaced repetition reminder: quiz date + 7 days for scores < 5/5

## Multi-Conversation Workflow

This is the key design insight of Zee-tutor: **one course folder, multiple focused conversations.**

Don't do everything in one long conversation. Instead:

| Conversation Type | Purpose | Rules |
|---|---|---|
| **Course Builder** | Generate syllabus, chapters, labs, projects | Don't get sidetracked into long explanations |
| **Chapter Clarification** | Ask questions about specific chapters | Read only relevant chapter(s), don't modify wiki files |
| **Lab/Project Coaching** | Get help on exercises | Help reasoning, don't reveal solution unless asked |

## Wiki Structure Reference

### index.md

Content catalog. Every page gets an entry with link, summary, and date:

```markdown
## Chapters
- [03. Ownership](chapters/03-ownership.md) — Rust's ownership model. *2026-04-21*

## Notes
- [Quiz: Ownership](notes/quiz-03-ownership.md) — Score: 4/5. *2026-04-21*

## Labs
- [Lab 1: Name Registry](labs/lab-01-name-registry/README.md) — Ownership in practice. *2026-04-22*

## Projects
- [Project 1: Mini Database](projects/proj-01-mini-database/README.md) — Ch 01-06. *2026-04-25*
```

### log.md

Chronological activity log:

```markdown
- 2026-04-21 — Generated syllabus.md (12 chapters planned)
- 2026-04-21 — Generated chapters/03-ownership.md
- 2026-04-21 — Generated notes/quiz-03-ownership.md
- 2026-04-21 — Quiz taken: 03-ownership — 4/5
```

### progress.md

Learning dashboard:

```markdown
# Progress Dashboard
- Course: Rust Fundamentals
- Goal: engineering
- Chapters completed: 3/12

## Chapter Status
| Ch | Topic | Read | Quiz | Score | Next Review |
|----|-------|------|------|-------|-------------|
| 01 | Variables | ✅ | ✅ | 5/5 | — |
| 02 | Functions | ✅ | ✅ | 3/5 | 2026-04-28 |
| 03 | Ownership | ✅ | ✅ | 4/5 | 2026-04-28 |

## Concepts to Review
- Ch 02: closures as arguments (scored ⚠️ on Q4)
- Ch 03: why move ≠ memory relocation (scored ⚠️ on Q3)
```

## Reference Files

The `refs/` directory contains the format specifications that Zee-tutor follows when generating content:

| File | Purpose |
|---|---|
| `refs/chapter-format.md` | Chapter structure: front matter, opening hook, think stops, common mistakes, key takeaways |
| `refs/quiz-format.md` | Quiz structure: 5 questions, mixed types, judgment format |
| `refs/lab-format.md` | Lab structure: README, starter code, tests, hints, stretch goals |
| `refs/project-format.md` | Project structure: milestones, architecture, design decisions |
| `refs/assignment-quality.md` | Quality gates: coherence check, TODO design, publishability gate, review protocol |
| `refs/examples/chapter-example.md` | Example: a complete Rust Ownership chapter |
| `refs/examples/quiz-example.md` | Example: a completed quiz with judgments |
| `refs/examples/lab-example.md` | Example: a lab README for a Name Registry exercise |
| `refs/examples/project-example.md` | Example: a project README for a Mini KV Store |

You can customize these reference files to change how Zee-tutor generates content for your specific needs.

## Chapter Quality Standards

Every chapter Zee-tutor generates follows strict quality rules:

1. **500-900 lines** for substantial topics — depth over brevity
2. **Examples before definitions** — show the thing working, then explain why
3. **One concept per H2 section** — never bundle two ideas under one heading
4. **2-4 Think Stops** per chapter — Socratic pauses guiding specific reasoning chains
5. **Code examples must be runnable** — no `...` elisions
6. **Thinking process externalization** — before key code, show the reasoning chain: problem → mental model → decision
7. **Line-by-line explanations** — numbered lists (①②③) after key code blocks
8. **Contrast arguments** — at least 2 per chapter: "Why this approach, not that one?"
9. **Pattern extraction** — at least 1 reusable thinking rule per chapter
10. **Coding traps** — actual code errors with symptoms and fixes, not just conceptual misconceptions
11. **Cross-links** — connect to prerequisite and next chapters via `[[wiki-links]]`
12. **Depth adapts to goal** — exam emphasizes definitions/edge cases, understanding emphasizes intuition, engineering emphasizes real code and tradeoffs

## FAQ

### How is this different from just asking ChatGPT to teach me?

Three key differences:
1. **Persistent output.** You get files you own forever, not a chat log you'll never re-read.
2. **Structured curriculum.** Full syllabus with planned chapters, labs, and projects — not ad-hoc responses.
3. **Multi-conversation design.** You use separate focused conversations for building vs. asking vs. practicing, avoiding context pollution.

### Can I learn any subject?

Zee-tutor works best for subjects where text-based learning is effective: programming languages, computer science, mathematics, system design, academic topics. It's less suitable for purely physical skills (sports, musical instruments) or subjects requiring extensive visual/aural feedback.

### Is Zee-tutor suitable for beginners?

Absolutely. The first question it asks is your current level. For beginners, chapters include more foundational explanations. For intermediate learners, it skips basics and goes deeper.

### Can I get the content in Chinese?

Yes. Zee-tutor auto-detects your language or asks during setup. All generated content — chapters, quizzes, labs, projects — will be in your chosen language. Code identifiers and untranslatable technical terms stay in English.

### What if a chapter's explanation is unclear?

Switch to a Chapter Clarification conversation and point out the specific section. Zee-tutor will revise that section of the chapter file, so future readers (including future you) benefit from the fix.

### Can I customize the teaching style?

Yes. The `refs/` files define all format rules. Edit them to change chapter structure, quiz design, lab requirements, or quality standards. For example, if you prefer shorter chapters, adjust the chapter format specification.

### How do I use the same course across multiple conversations?

The course folder is your shared memory. Start a new conversation with one of the [conversation templates](#conversation-templates), pointing to the same course folder. Zee-tutor reads the wiki files to understand your full situation.

### What platforms support this skill?

Zee-tutor is a Claude Code skill. It works wherever Claude Code runs: CLI (macOS/Linux/Windows), VS Code extension, JetBrains extension.

## Contributing

Contributions are welcome! Areas where help is especially valuable:

- **Reference files** — improve format specifications and examples
- **Language support** — translations and localization
- **New assignment types** — beyond labs and projects
- **Quality improvements** — edge cases, better question design patterns

### How to Contribute

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request with a clear description

### Bug Reports

Found a bug? Please include:
- The prompt you used
- What Zee-tutor generated
- What you expected instead

## License

MIT License — see [LICENSE](LICENSE) file for details.
