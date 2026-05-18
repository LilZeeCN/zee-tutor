# Course Index — Example

This file shows what a populated `index.md` and `log.md` look like for a course that has been running for a few weeks.

---

## index.md

```markdown
# Course Index

## Syllabus
- [Syllabus](syllabus.md) — Course roadmap with 12 chapters. *2026-04-20*

## Chapters
- [01. Variables and Types](chapters/01-variables-and-types.md) — Variable declarations, basic types, immutability-by-default, shadowing. *2026-04-20*
- [02. Functions and Control Flow](chapters/02-functions-and-control-flow.md) — Function definitions, if/else, loops, scope and block expressions. *2026-04-21*
- [03. Ownership](chapters/03-ownership.md) — Rust's ownership model: moves, drops, the Copy trait, ownership transfer in functions. *2026-04-21* (revised 2026-04-30)
- [04. Borrowing and References](chapters/04-borrowing-and-references.md) — Immutable and mutable references, borrow checker rules, reference scopes. *2026-04-22*

## Notes
- [Quiz: Variables and Types](notes/quiz-01-variables.md) — 5 questions on variables and types. Score: 5/5. *2026-04-20*
- [Quiz: Functions and Control Flow](notes/quiz-02-functions.md) — 5 questions on functions and control flow. Score: 3/5. *2026-04-21*
- [Quiz: Ownership](notes/quiz-03-ownership.md) — 5 questions on ownership. Score: 4/5. *2026-04-21*
- [Quiz: Ownership (re-quiz)](notes/quiz-03-ownership-requiz-01.md) — 5 focused questions on weak concepts. Score: 5/5. *2026-04-28*

## Labs
- [Lab 1: Name Registry](labs/lab-01-name-registry/README.md) — Ownership vs borrowing in practice. *2026-04-22*

## Projects
(No projects generated yet — first project scheduled after Ch 07)
```

---

## log.md

```markdown
- 2026-04-20 — Course initialized: Rust Fundamentals, 12 chapters, goal: engineering, language: English
- 2026-04-20 — Generated syllabus.md
- 2026-04-20 — Generated chapters/01-variables-and-types.md
- 2026-04-20 — Generated notes/quiz-01-variables.md
- 2026-04-20 — Quiz taken: 01-variables-and-types — 5/5
- 2026-04-21 — Generated chapters/02-functions-and-control-flow.md
- 2026-04-21 — Generated notes/quiz-02-functions.md
- 2026-04-21 — Quiz taken: 02-functions-and-control-flow — 3/5
- 2026-04-21 — Generated chapters/03-ownership.md
- 2026-04-21 — Generated notes/quiz-03-ownership.md
- 2026-04-21 — Quiz taken: 03-ownership — 4/5
- 2026-04-22 — Generated chapters/04-borrowing-and-references.md
- 2026-04-22 — Generated labs/lab-01-name-registry/
- 2026-04-25 — Lab 01 review: passed, no clone calls, idiomatic signatures
- 2026-04-28 — Re-quiz: 02-functions — 4/5 (improved, review cleared)
- 2026-04-28 — Re-quiz: 03-ownership — 5/5 (mastered)
- 2026-04-30 — Revised chapters/03-ownership.md: expanded "Why Move" section, added C++ shared_ptr contrast
```
