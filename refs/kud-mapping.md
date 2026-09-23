# KUD Mapping (Know / Understand / Do)

Explicit mapping of what factual knowledge, conceptual understanding, and practical skills each chapter targets. Added to each chapter's entry in the syllabus.

## Evidence Foundation

Wiggins & McTighe (2005) KUD unit-level planning; Anderson & Krathwohl (2001) revised Bloom's taxonomy (Know → remembering, Understand → conceptual understanding, Do → applying and creating); Black & Wiliam (1998) formative assessment on clearly specified targets.

## What KUD Mapping Does

For each chapter in the syllabus, KUD mapping makes explicit three types of learning targets:

- **Know** — Specific, testable facts. Things the learner can recall directly.
- **Understand** — Transferable insights. Ideas the learner can apply to novel situations.
- **Do** — Observable skills. Things the learner can produce, perform, or demonstrate.

This mapping feeds into quiz design (each quiz must cover all three types) and the chapter-level assessment alignment table (see `refs/backwards-design.md`).

## Format and Quantities

The per-chapter template lives in the Chapter Roadmap section of `refs/syllabus-format.md`. Suggested quantities for a standard chapter (adapt for a narrow topic; include at least one specific target of each type):

- Know: 3–6 items per chapter
- Understand: 1–2 items per chapter
- Do: 2–4 items per chapter

## Quality Rules

### Know Items

- Must be **specific facts**, not topics or categories.
- **Test:** Could you write a quiz question directly from this item?
  - Good: "The `&str` type is a borrowed reference to a UTF-8 string slice."
  - Bad: "String types in Rust."
- Must be **verifiable** — there is a correct answer, not a matter of opinion.

### Understand Items

- Must pass the **independence test:** could a student derive this understanding just from reading the Do statements? If yes, it is not independent — it is a skill description masquerading as understanding.
- Must pass the **transfer test:** would a student who genuinely held this idea behave differently in a novel situation? If not, it is too thin.
  - Good: "Ownership is not about memory management rules but about establishing a single responsible party for each resource — a model that generalizes beyond Rust."
  - Bad: "How ownership works in Rust." (This is a topic, not an understanding.)
- Must be **generalizable** — if it only applies to one specific example, it is a fact (Know), not an understanding.

### Do Items

- Must name what the learner **produces or performs**, not vague internal states.
  - Good: "Write functions that take ownership of input parameters and return owned values."
  - Bad: "Understand how to use ownership in functions." (This is not observable.)
- Must be **assessable** through quiz questions, lab tasks, or project milestones.
- Must be **concrete** enough that "done" vs. "not done" is unambiguous.

## Integration with Quiz Design

Each quiz (5 questions) must cover all three KUD types:

| KUD Type | Minimum per quiz | Typical question types |
|---|---|---|
| Know | 1 question | concept, code-read |
| Understand | 1 question | compare, discrimination |
| Do | 1 question | code-write, debug |

The `**Concepts tested:**` field in each quiz question (see `refs/quiz-format.md`) should tag which KUD type the question addresses. This ensures balanced assessment coverage.

## Integration with Assessment Alignment

KUD items guide the chapter-level Assessment Alignment table in `syllabus.md` (see `refs/backwards-design.md`): Know items are typically evidenced by quiz questions, Understand items by quiz or interleaved-review transfer questions, Do items by labs and project milestones.

Coverage is checked at the **concept** level — every concept in a chapter's budget needs at least one planned assessment in the alignment table. There is no requirement that every individual KUD item receive its own quiz question: a quiz has 5 questions and must include at least 1 Know, 1 Understand, and 1 Do item (see Integration with Quiz Design above).

Goal-type emphasis (which KUD type to weight for exam / understanding / engineering / balanced): see the goal-type table in `SKILL.md` (single authority).
