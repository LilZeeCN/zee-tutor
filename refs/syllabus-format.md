# Syllabus Format Specification

The syllabus is the course contract. It defines what the learner will learn, in what order, and when practice happens. Generate it once during course initialization, then follow it strictly for chapter generation.

## File Structure

```markdown
# {Course Title} — Syllabus

- Subject: {e.g. Rust, Python, Data Structures}
- Goal: exam | understanding | engineering | balanced
- Level: beginner | intermediate | advanced
- Language: {match learner's language}
- Total chapters: {N}
- Started: YYYY-MM-DD

---

## Learning Outcomes

### Enduring Understandings
1. {transferable insight 1}
2. {transferable insight 2}

### Essential Questions
1. {open, recurring question 1}
2. {open, recurring question 2}

### Terminal Skills
1. {observable skill the learner will demonstrate by course completion}
2. {observable skill 2}

---

## Chapter Roadmap

### Ch 01: {Title}
**Description:** One-line description of what this chapter covers.
**Key concepts:** List the new language features or concepts introduced. This is the "vocabulary budget" — chapters may only use syntax/concepts from this chapter or earlier ones.
**Know:**
- {specific, testable fact 1}
- {specific, testable fact 2}
- {specific, testable fact 3}
**Understand:**
- {transferable insight 1}
**Do:**
- {observable skill 1}
- {observable skill 2}

### Ch 02: {Title}
**Description:** ...
**Key concepts:** ...

(continue for all chapters)

---

## Practice Schedule

### Labs
| Lab | Title | After Ch | Target Chapters | Difficulty |
|-----|-------|----------|-----------------|------------|
| 1 | {title} | Ch {N} | {chapters} | beginner |
| 2 | {title} | Ch {N} | {chapters} | intermediate |
...typically every 1-2 chapters

### Projects
| Project | Title | After Ch | Target Chapters | Difficulty |
|---------|-------|----------|-----------------|------------|
| 1 | {title} | Ch {N} | {chapters} | intermediate |
| 2 | {title} | Ch {N} | {chapters} | advanced |
...typically every 4-6 chapters

### Interleaved Reviews
| Review | After Ch | Source Chapters | Exercise Types |
|--------|----------|-----------------|----------------|
| 1 | Ch {N} | Ch 01-03 | discrimination, free recall |
| 2 | Ch {N} | Ch 04-06 | error correction, brain dump |
...typically every 3-4 chapters

### Assessment Alignment
| Ch | Core Concept | Assessed By | Type |
|----|-------------|-------------|------|
| 01 | {concept} | Quiz 1 Q1, Q3 | quiz |
| 02 | {concept} | Lab 1 Task 2 | lab |
| 05 | {concept} | Project 1 Milestone 2 | project |
...
```

## Design Rules

1. **Concept budget is mandatory.** Every chapter must list the new concepts it introduces. No chapter may use syntax or concepts from future chapters without an explicit forward-reference note (see `refs/chapter-format.md`).
2. **Progressive complexity.** Each chapter builds on previous ones. Prerequisites must form a valid DAG — no circular dependencies.
3. **Lab placement.** Labs appear after the chapter(s) they exercise. A lab after Ch 03 covers Ch 01-03 material. Place labs every 1-2 chapters for hands-on subjects, every 2-3 for conceptual subjects.
4. **Project placement.** Projects appear after a group of chapters and synthesize multiple concepts. Place projects every 4-6 chapters. The first project should not appear before Ch 04.
5. **Scope alignment.** Total chapters should match the subject's natural granularity:
   - Narrow topic (e.g. "Rust ownership"): 4-6 chapters
   - Medium topic (e.g. "Rust fundamentals"): 8-14 chapters
   - Broad topic (e.g. "Full Rust course"): 16-24 chapters
6. **Adapt by goal type:**
   - `exam` → organize around exam topics, mark which chapters are high-weight
   - `understanding` → build from fundamentals to abstractions, allow deeper tangents
   - `engineering` → front-load practical patterns, include more labs and projects
   - `balanced` → standard progression with mixed practice
7. **Learning outcomes before chapter sequence.** Define the Enduring Understandings, Essential Questions, and Terminal Skills BEFORE planning the chapter roadmap. This is backwards design (Wiggins & McTighe, 2005). See `refs/backwards-design.md`.
8. **KUD mapping is mandatory.** Every chapter must specify Know, Understand, and Do items. See `refs/kud-mapping.md` for quality rules.
9. **Assessment alignment is mandatory.** Every concept in every chapter's concept budget must be mapped to at least one assessment (quiz question, lab task, or project milestone). Run the alignment check per `refs/backwards-design.md` Section 5 before finalizing the syllabus.

## After Generation

1. Save as `syllabus.md` in the course root.
2. Add entry to `index.md`.
3. Append to `log.md`.
4. Proceed to generate Ch 01.
