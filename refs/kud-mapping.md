# KUD Mapping (Know / Understand / Do)

Explicit mapping of what factual knowledge, conceptual understanding, and practical skills each chapter targets. Added to each chapter's entry in the syllabus.

## Evidence Foundation

- **Wiggins & McTighe (2005)** — KUD (Know/Understand/Do) is the canonical unit-level planning architecture. Clarity about what students should know, understand, and be able to do is the foundation of aligned instruction.
- **Anderson & Krathwohl (2001)** — Revised Bloom's taxonomy: Know maps to remembering (factual recall), Understand maps to understanding and applying (conceptual transfer). These are different cognitive operations requiring different assessment approaches.
- **Black & Wiliam (1998)** — Formative assessment operates on the gap between current and desired performance. That gap can only be identified if the desired performance is clearly specified — which KUD does at the chapter level.

## What KUD Mapping Does

For each chapter in the syllabus, KUD mapping makes explicit three types of learning targets:

- **Know** — Specific, testable facts. Things the learner can recall directly.
- **Understand** — Transferable insights. Ideas the learner can apply to novel situations.
- **Do** — Observable skills. Things the learner can produce, perform, or demonstrate.

This mapping feeds into quiz design (each quiz must cover all three types) and the assessment alignment table (see `refs/backwards-design.md`).

## KUD Format Per Chapter

Added to each chapter entry in `syllabus.md`:

```markdown
### Ch 01: {Title}
**Description:** One-line description.
**Key concepts:** {concept budget — existing field}
**Know:**
- {specific, testable fact 1}
- {specific, testable fact 2}
- {specific, testable fact 3}
**Understand:**
- {transferable insight 1 — what the learner carries to new situations}
**Do:**
- {observable skill 1 — what the learner can produce or demonstrate}
- {observable skill 2}
```

**Target quantities:**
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

## Goal-Type Adaptation

### `exam` — Exam Preparation
- **Know items emphasized:** definitions, edge cases, facts that appear on exams.
- Understand items focus on what typically gets tested in exam format.
- Do items are traceable — the learner should be able to execute them mentally under time pressure.

### `understanding` — Deep Understanding
- **Understand items emphasized:** transferable insights, mental models, the "why."
- Know items are the minimum facts needed to support understanding.
- Do items are demonstrations of understanding — applying the insight to novel situations.

### `engineering` — Practical Engineering
- **Do items emphasized:** production skills, real-world patterns, debugging strategies.
- Know items are practical facts needed for engineering decisions.
- Understand items are the design principles behind the skills.

### `balanced` — Mixed
- Even distribution across Know, Understand, and Do.
- No strong bias in any direction.

## Integration with Assessment Alignment

The KUD mapping directly feeds the Assessment Alignment table in `refs/backwards-design.md`:

- Every **Know** item must be assessed by at least one quiz question (factual recall).
- Every **Understand** item must be assessed by at least one question or lab task requiring transfer.
- Every **Do** item must be assessed by at least one code-write question, lab task, or project milestone.

If a KUD item has no assessment, it must be added or the item must be removed from the syllabus.
