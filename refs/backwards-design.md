# Backwards Design for Syllabus

Backwards design (Understanding by Design) for Zee-tutor syllabus generation: define learning outcomes first, then assessment evidence, then the chapter sequence.

## Evidence Foundation

- **Wiggins & McTighe (1998, 2005)** — Understanding by Design (UbD): effective curriculum starts from desired learning outcomes and works backwards to plan instruction. Three stages: Identify desired results → Determine acceptable evidence → Plan learning experiences.
- **Biggs & Tang (2011)** — Constructive alignment: outcomes, assessments, and teaching activities must form a coherent system. Misalignment (e.g., teaching for understanding but testing for recall) is the most common cause of poor learning outcomes.
- **Hattie (2009)** — Clarity of learning intentions is among the highest-leverage factors in achievement (d = 0.56). Learners who know where they are going learn more efficiently.

## How This Enhances Zee-tutor

Zee-tutor syllabi currently start from **topic sequences and concept budgets** — a forward-design approach. Backwards design adds a **pre-step**: before planning chapters, define what the learner should understand, know, and do by the end. Then design assessments that evidence those outcomes. Only then plan the chapter sequence.

This does **not** replace the existing `refs/syllabus-format.md`. It adds three new sections to it and modifies the generation sequence.

## Stage 1: Learning Outcomes

Define **before** the Chapter Roadmap. These become the contract that every chapter, quiz, lab, and project must serve.

### Enduring Understandings

2–4 transferable insights the learner will carry beyond the course. These are not topic-specific facts but **generalizable ideas** that change how the learner thinks about the subject.

**Quality check:** An enduring understanding passes the "10-year test" — would a practitioner still find this idea relevant a decade after learning the specifics?

**Example (Rust course):**
1. Memory management is not about rules but about ownership as a mental model for reasoning about resource lifetimes.
2. Type systems are not constraints but tools for expressing intent and catching errors before runtime.

### Essential Questions

2–3 open questions that recur and deepen across chapters. These are not answered by a single chapter but are **returned to repeatedly** with increasing sophistication.

**Quality check:** An essential question cannot be answered by looking it up. It requires judgment, argument, or the application of multiple concepts.

**Example (Rust course):**
1. When should the compiler enforce a rule vs. trust the programmer?
2. What makes code "safe" — and who decides?

### Terminal Skills

Observable skills the learner can demonstrate by course completion. These must be **assessable** — if you cannot test it, it is not a terminal skill.

**Quality check:** A terminal skill starts with an action verb (design, implement, debug, analyze), not "understand" or "know."

**Example (Rust course):**
1. Design data structures that use ownership and borrowing to prevent data races at compile time.
2. Debug common compiler errors related to lifetimes and suggest idiomatic fixes.

### Where This Goes in syllabus.md

```markdown
## Learning Outcomes

### Enduring Understandings
1. {understanding 1}
2. {understanding 2}
...

### Essential Questions
1. {question 1}
2. {question 2}
...

### Terminal Skills
1. {skill 1}
2. {skill 2}
...
```

Place this section **between the metadata header and the Chapter Roadmap** (see `refs/syllabus-format.md`).

## Stage 2: Assessment Alignment

After planning the Chapter Roadmap and Practice Schedule, verify that every concept is assessed and every assessment tests taught content.

### Assessment Alignment Table

One row per concept-to-assessment mapping. This table goes in `syllabus.md` after the Practice Schedule.

```markdown
### Assessment Alignment
| Ch | Core Concept | Assessed By | Type |
|----|-------------|-------------|------|
| 01 | ownership model | Quiz 1 Q1, Q4 | quiz |
| 02 | borrowing rules | Quiz 2 Q2, Lab 1 Task 2 | quiz, lab |
| 05 | trait bounds | Quiz 5 Q3, Project 1 M2 | quiz, project |
...
```

### Alignment Check (mandatory after syllabus generation)

Run this check before finalizing `syllabus.md`:

1. **Coverage check:** For every concept listed in every chapter's concept budget (Key Concepts), verify it appears in at least one row of the Assessment Alignment table.
   - If a concept has no assessment: either add an assessment or remove the concept from the chapter.
2. **Validity check:** For every assessment listed in the table, verify the concept it claims to test is actually in the chapter's concept budget.
   - If an assessment tests an untaught concept: either add the concept to the relevant chapter or redesign the assessment.
3. **KUD balance check:** Across all assessments, verify at least one Know item, one Understand item, and one Do item per chapter are assessed (see `refs/kud-mapping.md`).

**Output:** If any check fails, list the specific gaps and fix them before proceeding to chapter generation.

## Stage 3: Chapter Sequence

The existing Chapter Roadmap in `refs/syllabus-format.md` already serves this stage. The concept budget, progressive complexity (DAG), lab placement, and project placement rules remain unchanged.

The only change: the Chapter Roadmap is now **constrained** by the Learning Outcomes defined in Stage 1. Every chapter should contribute to at least one Enduring Understanding, address at least one Essential Question, or build at least one Terminal Skill.

## Generation Sequence (updated)

When generating a syllabus with backwards design:

1. Ask the learner for subject, goal type, level, language (existing).
2. **Define Learning Outcomes** — Enduring Understandings, Essential Questions, Terminal Skills (new).
3. **Plan the Chapter Roadmap** — topic sequence, concept budgets, KUD mapping per chapter.
4. **Plan the Practice Schedule** — labs, projects, interleaved reviews.
5. **Build the Assessment Alignment table** — map every concept to its assessment.
6. **Run the Alignment Check** — fix any gaps.
7. Save `syllabus.md`, update `index.md` and `log.md`.
8. Proceed to generate Ch 01.
