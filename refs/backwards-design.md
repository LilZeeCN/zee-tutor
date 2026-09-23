# Backwards Design for Syllabus

Backwards design (Understanding by Design) for zee-tutor syllabus generation: define learning outcomes first, then assessment evidence, then the chapter sequence.

## Evidence Foundation

Wiggins & McTighe (2005), Understanding by Design, and Biggs & Tang (2011), constructive alignment, inform the sequence. They do not validate this skill or guarantee a particular effect size.

## Stage 1: Learning Outcomes

Define **before** the Chapter Roadmap. These become the contract that every chapter, quiz, lab, and project must serve. The section template and its placement (between the metadata header and the Chapter Roadmap) live in `refs/syllabus-format.md`; the quantity and quality rules below are authoritative.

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

## Stage 2: Assessment Alignment

After planning the Chapter Roadmap and Practice Schedule, build the Assessment Alignment table in `syllabus.md` (after the Practice Schedule). The table is **chapter-level**: one row per core concept, mapped to the planned assessments that will evidence it. Do not reference question numbers — quizzes do not exist yet at syllabus time.

```markdown
### Assessment Alignment
| Ch | Core Concept | Planned Assessments |
|----|-------------|---------------------|
| 01 | ownership model | Ch 01 quiz |
| 02 | borrowing rules | Ch 02 quiz, Lab 1 |
| 05 | trait bounds | Ch 05 quiz, Project 1 |
```

### Alignment Check (mandatory, performed while building the table)

Build the table by walking every chapter's concept budget top to bottom. The completed table **is** the check output — no separate checklist is produced.

1. **Coverage:** every concept in every chapter's Key Concepts appears in the table with at least one planned assessment (quiz, lab, project, or interleaved review). If a concept has no assessment: add one, or remove the concept from the chapter.
2. **Validity:** every assessment named in the table actually exists in the Practice Schedule (or is the chapter's own quiz). If an assessment would test an untaught concept: add the concept to a chapter, or drop the mapping.

Question-level KUD balance is enforced later, at quiz generation time: every quiz must include at least 1 Know, 1 Understand, and 1 Do item (see `refs/quiz-format.md` and `refs/kud-mapping.md`).

## Stage 3: Chapter Sequence

The Chapter Roadmap in `refs/syllabus-format.md` serves this stage. The concept budget, progressive complexity (Prerequisites DAG), lab placement, and project placement rules apply unchanged.

The only addition: the Chapter Roadmap is **constrained** by the Learning Outcomes defined in Stage 1. Every chapter should contribute to at least one Enduring Understanding, address at least one Essential Question, or build at least one Terminal Skill.

## Generation Sequence

The single authoritative generation sequence lives in the Course initialization steps of `SKILL.md`. Backwards design contributes the ordering constraints: Learning Outcomes (Stage 1) come before the Chapter Roadmap; the Assessment Alignment table and its check (Stage 2) come before finalizing the syllabus.
