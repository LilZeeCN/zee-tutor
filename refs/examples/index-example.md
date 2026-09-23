# Course Index — Example

This file shows what a populated `index.md` and `log.md` look like for a course that has been running for a few weeks (snapshot: 2026-04-30). These are legacy-policy records, preserved to demonstrate compatibility; new assessment events use the structured metadata in `refs/index-format.md`.

---

## index.md

```markdown
# Course Index

## Syllabus
- [Syllabus](syllabus.md) — Course roadmap with 12 chapters. *2026-04-18*

## Chapters
- [01. Variables and Types](chapters/01-variables-and-types.md) — Variable declarations, basic types, immutability-by-default, shadowing. *2026-04-18*
- [02. Functions and Control Flow](chapters/02-functions-and-control-flow.md) — Function definitions, if/else, loops, scope and block expressions. *2026-04-20*
- [03. Ownership — Rust's Core Design](chapters/03-ownership.md) — Rust's ownership model: moves, drops, the Copy trait, ownership transfer in functions. *2026-04-21*

## Notes
- [Quiz: Variables and Types](notes/quiz-01-variables-and-types.md) — 5 questions on variables and types. Score: 5/5. *2026-04-20*
- [Quiz: Functions and Control Flow](notes/quiz-02-functions-and-control-flow.md) — 5 questions on functions and control flow. Score: 3/5. *2026-04-21*
- [Quiz: Ownership](notes/quiz-03-ownership.md) — 5 questions on ownership. Score: 4/5. *2026-04-21*
- [Quiz: Functions and Control Flow (re-quiz)](notes/quiz-02-functions-and-control-flow-requiz-01.md) — 5 focused questions on weak concepts. Score: 4/5. *2026-04-28*
- [Quiz: Ownership (re-quiz)](notes/quiz-03-ownership-requiz-01.md) — 5 focused questions on weak concepts. Score: 5/5. *2026-04-28*

## Labs
- [Lab 1: Temperature Converter](labs/lab-01-temperature-converter/README.md) — Warm-up: functions, control flow, and expression returns. *2026-04-21*
- [Lab 2: Ownership in Practice](labs/lab-02-ownership-in-practice/README.md) — Predicting and fixing move errors in real code. *2026-04-22*

## Projects
(No projects generated yet — first project scheduled after Ch 08)
```

---

## log.md

```markdown
- 2026-04-18 — Course initialized: Rust Fundamentals, 12 chapters, goal: engineering, language: English
- 2026-04-18 — Generated syllabus.md
- 2026-04-18 — Generated chapters/01-variables-and-types.md
- 2026-04-20 — Generated notes/quiz-01-variables-and-types.md
- 2026-04-20 — Quiz taken: 01-variables-and-types — 5/5 (maintenance review 2026-05-20)
- 2026-04-20 — Generated chapters/02-functions-and-control-flow.md
- 2026-04-21 — Generated notes/quiz-02-functions-and-control-flow.md
- 2026-04-21 — Quiz taken: 02-functions-and-control-flow — 3/5 (next review 2026-04-22)
- 2026-04-21 — Generated chapters/03-ownership.md
- 2026-04-21 — Generated notes/quiz-03-ownership.md
- 2026-04-21 — Quiz taken: 03-ownership — 4/5 (next review 2026-04-24)
- 2026-04-21 — Generated labs/lab-01-temperature-converter/
- 2026-04-22 — Lab 01 review: passed — clean control flow, idiomatic expression returns
- 2026-04-22 — Generated labs/lab-02-ownership-in-practice/
- 2026-04-25 — Lab 02 review: passed — no unnecessary clone calls, idiomatic ownership transfer
- 2026-04-28 — Generated notes/quiz-02-functions-and-control-flow-requiz-01.md
- 2026-04-28 — Re-quiz: 02-functions-and-control-flow — 4/5 (cleared; next review 2026-05-05)
- 2026-04-28 — Generated notes/quiz-03-ownership-requiz-01.md
- 2026-04-28 — Re-quiz: 03-ownership — 5/5 (legacy maintenance review 2026-05-28)
- 2026-04-30 — Revised chapters/03-ownership.md: expanded "Why Don't Integers Move?" section with a double-free walkthrough
```
