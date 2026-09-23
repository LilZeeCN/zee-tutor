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
1. {transferable insight — 2-4 items}
2. {transferable insight 2}

### Essential Questions
1. {open, recurring question — 2-3 items}
2. {open, recurring question 2}

### Terminal Skills
1. {observable skill the learner will demonstrate by course completion}
2. {observable skill 2}

---

## Chapter Roadmap

### Ch 01: {Title}
**File:** chapters/01-topic.md
**Description:** One-line description of what this chapter covers.
**Prerequisites:** none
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
**File:** chapters/02-topic.md
**Description:** ...
**Prerequisites:** Ch 01
**Key concepts:** ...
**Know:** / **Understand:** / **Do:** — same full structure as Ch 01. Required
for EVERY chapter; do not abbreviate later chapters.

(continue for all chapters)

---

## Practice Schedule

### Labs
| Lab | Title | After Ch | Target Chapters | Difficulty |
|-----|-------|----------|-----------------|------------|
| 1 | {title} | Ch {N} | {chapters} | guided |
| 2 | {title} | Ch {N} | {chapters} | structured |
...place as needed for practice; mark each assignment required or optional

### Projects
| Project | Title | After Ch | Target Chapters | Difficulty |
|---------|-------|----------|-----------------|------------|
| 1 | {title} | Ch {N} | {chapters} | structured |
| 2 | {title} | Ch {N} | {chapters} | open |
...place after prerequisites; mark each assignment required or optional

### Interleaved Reviews
| Review | After Ch | Source Chapters | Exercise Types |
|--------|----------|-----------------|----------------|
| 1 | Ch {N} | Ch 01-03 | discrimination, free-recall |
| 2 | Ch {N} | Ch 04-06 | error-correction, brain-dump |
...typically every 2-3 chapters, drawing on 2-3 recent chapters

### Assessment Alignment
| Ch | Core Concept | Planned Assessments |
|----|-------------|---------------------|
| 01 | {concept} | Ch 01 quiz |
| 02 | {concept} | Ch 02 quiz, Lab 1 |
| 05 | {concept} | Ch 05 quiz, Project 1 |
...chapter-level: one row per core concept, mapped to planned assessment(s).
No question numbers — quizzes do not exist yet at syllabus time.
```

## Design Rules

0. **Chapter heading anchor.** `scripts/lint.py` counts chapters by matching `### Ch {NN}:` headings. Chinese courses use the fixed form `### 第{NN}章：{标题}` (e.g. `### 第01章：变量与类型`); other non-English courses keep the English `### Ch {NN}:` prefix. Do not improvise other heading forms — lint's chapter-count check depends on this.
1. **Concept budget is mandatory.** Every chapter must list the new concepts it introduces. No chapter may use syntax or concepts from future chapters without an explicit forward-reference note (see `refs/chapter-format.md`).
2. **Progressive complexity.** Each chapter builds on previous ones. The `Prerequisites:` field is required for every chapter and must form a valid DAG — no circular dependencies.
3. **Lab placement.** Labs appear after the chapter(s) they exercise and target the 1-2 chapters they practice (see `refs/lab-format.md`). Place labs every 1-2 chapters for hands-on subjects, every 2-3 for conceptual subjects.
4. **Project placement.** Usually synthesize three or more chapters after chapter 4. Use the demonstrated-prerequisite and explicit short-course capstone rules in `refs/project-format.md`; the learner's requested short capstone need not satisfy a contradictory four-chapter minimum.
5. **Scope alignment.** Match chapters to the learner's goal, prior knowledge, and time. The ranges below are examples, not minimum quotas:
   - Narrow topic (e.g. "Rust ownership"): 4-6 chapters
   - Medium topic (e.g. "Rust fundamentals"): 8-14 chapters
   - Broad topic (e.g. "Full Rust course"): 16-24 chapters
6. **Adapt by goal type:** see the goal-type table in `SKILL.md` (single authority for goal-type adaptation).
7. **Learning outcomes before chapter sequence.** Define the Enduring Understandings, Essential Questions, and Terminal Skills BEFORE planning the chapter roadmap. Quantity and quality rules live in `refs/backwards-design.md`.
8. **KUD mapping is mandatory.** Every chapter must specify Know, Understand, and Do items. Suggested quantities and quality rules: `refs/kud-mapping.md`. **KUD label anchor:** `scripts/lint.py` counts KUD items by matching the bold labels `**Know:**`, `**Understand:**`, `**Do:**`. Chinese courses use the fixed translations `**知道：**`, `**理解：**`, `**会做：**`; other non-English courses keep the English labels. Do not improvise synonyms — lint's checker reports missing KUD anchors rather than silently skipping them.
9. **Assessment alignment is mandatory.** Every concept in every chapter's concept budget must appear in the Assessment Alignment table with at least one planned assessment (quiz, lab, project, or interleaved review). Run the check per the Alignment Check section in `refs/backwards-design.md` before finalizing the syllabus.
10. **Difficulty is scaffold density, not audience level.** The Difficulty column uses the tiers `guided | structured | open` defined in the Difficulty Tiers section of `refs/assignment-quality.md`. (The `Level:` metadata field keeps beginner/intermediate/advanced — it describes the learner, not the assignment; the two vocabularies are unrelated.) Plan fading support as skill develops; restore it when the performance rules call for remediation. The syllabus records the planned tier; at generation time the tier may be adjusted per the learner-performance rules in `refs/assignment-quality.md`.

## After Generation

Follow the course initialization steps in `SKILL.md` — the single authority for the generation sequence. File naming and linking conventions: see the Linking & Naming section in `refs/index-format.md`.
