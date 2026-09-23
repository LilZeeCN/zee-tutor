# zee-tutor — Wiki-Based Learning for Claude Code

[简体中文](README_CN.md)

**zee-tutor** is a Claude Code skill for building a course as a durable Markdown wiki. It helps plan a learning path, create lessons and practice, answer questions, assess actual work, and keep a useful progress record. Continue in the current conversation or start another: the course files carry the context.

## What it does

- **Plans around outcomes.** Connects learning outcomes, prerequisites, Know / Understand / Do targets, chapters, and assessments before generating the course.
- **Teaches and clarifies.** Creates worked explanations and helps with course questions without requiring a separate conversation for every mode.
- **Supports code and non-code subjects.** Builds labs, projects, quizzes, proofs, calculations, analyses, and other subject-appropriate practice.
- **Keeps progress evidence-based.** Records submitted answers, assistance, scores, and review dates. A generated lesson or one unconfirmed full score does not count as proof of mastery.
- **Checks content and records.** Encourages source checks for disputed claims, distinguishes expected from executed results, and includes a local linter for course structure and assessment consistency.

## How a course is organized

Each course is a folder the learner owns:

```text
my-course/
├── syllabus.md       # outcomes, roadmap, prerequisites, assessment alignment
├── chapters/         # lessons and worked examples
├── notes/            # quizzes, diagnostics, and review records
├── labs/             # focused practice
├── projects/         # integrative work
├── refs/             # learner-provided or cited course material
├── index.md          # linked content catalog
├── log.md            # append-only activity and assessment events
└── progress.md       # current dashboard backed by records
```

The wiki preserves the course and learning history across sessions. It does not replace source verification or infer learning from generated content.

## Quick start

Install the skill, start a new Claude Code session, then ask for a course. For example:

```text
Use zee-tutor to start a short course on Rust ownership.
Goal: understanding. Level: beginner. Language: English.
Course folder: ./rust-ownership.
```

You can also ask it to continue a course, explain a section, create a quiz, coach a lab, or review submitted work. It reads only the course files needed for that task.

## Learning records

Quizzes use five questions and subject-appropriate tasks. The skill records the learner's actual responses and any assistance, and preserves completed attempts. Review scheduling is an explicit heuristic. Stronger mastery claims require independent delayed retrieval and transfer evidence; scores alone do not establish lasting learning.

Run the course checker when resuming an initialized course or after updating its records:

```bash
python3 /path/to/zee-tutor/scripts/lint.py /path/to/my-course
```

The checker validates structure, links, identifiers, assessment arithmetic, and consistency between the index, log, and progress files. It cannot establish factual accuracy or prove learning effectiveness.

## Install

Clone the repository into Claude Code's personal skills directory:

```bash
git clone https://github.com/LilZeeCN/zee-tutor.git ~/.claude/skills/zee-tutor
```

Start a new Claude Code session after installation so the skill is available.

## Repository map

- `SKILL.md` — the skill entry point and workflow
- `refs/` — course design, content evidence, lesson and assessment formats, and examples
- `scripts/lint.py` — course consistency checker
- `scripts/tests/` — regression checks for the checker

Run the checker regression suite from the repository root with:

```bash
bash scripts/tests/test_lint.sh
```

## Contributing

Issues and pull requests are welcome. Please keep course files, assessment evidence, and progress claims consistent with the rules in `SKILL.md` and `refs/`.

## License

MIT — see [LICENSE](LICENSE).
