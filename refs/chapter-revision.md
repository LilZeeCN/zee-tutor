# Chapter Revision Specification

When a chapter is found to be unclear, incomplete, or factually wrong, it must be revised. This spec governs how revisions happen without breaking the rest of the wiki.

## When to Revise

| Trigger | Initiator | Scope |
|---------|-----------|-------|
| Learner repeatedly confused by the same section in clarification chat | Tutor detects pattern (≥3 questions on the same section within a single conversation) | Section-level |
| Learner explicitly says "this chapter is unclear" or "revise this section" | Learner | Section-level or full chapter |
| Factual error discovered | Either party | Targeted fix |
| Forward-reference violation (uses concept from future chapter without note) | Tutor or lint | Targeted fix |
| Post-quiz reveals systematic misunderstanding tied to chapter quality | Tutor | Section-level |

Do NOT revise a chapter just because the learner didn't read it carefully. Revision is for durable problems with the chapter itself.

## Revision Procedure

1. **Read the current chapter** and identify the exact sections to change.
2. **Read `syllabus.md`** to verify the revision stays within the chapter's concept budget. A revision must not silently expand the concept budget.
3. **Revise the target sections.** The rest of the chapter stays unchanged. Do not rewrite the whole chapter unless the problems are pervasive (≥40% of sections need work).
4. **Re-check quality** against `refs/chapter-format.md`. Every revised section must pass the same quality bar as a new chapter: why-first motivation, examples before definitions, runnable examples with input AND output, reader-language table columns, and (for engineering courses) When-to-use decision tables.
5. **Update cross-links** if any heading names changed. Other chapters or quizzes may link to anchors in this chapter.
6. **Leave `index.md` dates unchanged** — an entry's date is the date added and never changes. The revision is recorded in `log.md` only (next step).
7. **Append to `log.md`** — e.g. `- 2026-04-30 — Revised chapters/03-ownership.md: expanded "Why Move" section, added contrast with C++ shared_ptr`.
8. **Check dependent quizzes** — if the revision changes any content that a quiz question tests, review the quiz. If a not-yet-taken quiz question is now inaccurate, regenerate that question. Do not regenerate the entire quiz unless ≥2 questions are affected. For already-taken quizzes, see "Effect on Already-Taken Quizzes" below.

Requested revisions authorize related record maintenance. Keep index dates unchanged, update its summary only if the scope changes, and always append a revision event to the log.

## Scope Rules

### Section-Level Revision (default)
- Change one or more H2 sections.
- Keep all other sections, the opening hook, and the Key Takeaways unchanged unless they directly reference revised content.
- Minimum change principle: fix the problem, don't refactor adjacent text.

### Full-Chapter Revision (rare)
- Use only when ≥40% of sections need work or the chapter's concept budget has shifted.
- Must re-read the previous and next chapter to ensure continuity is preserved.
- Must re-pass all quality checks in `refs/chapter-format.md`.

## Effect on Already-Taken Quizzes

- Preserve historical answers and judgments; they record the assessment as it occurred, including possible grading errors. If the old prompt/key was wrong, append a correction note and flag the affected inference as invalid. Do not present the original grade as reliable evidence of what the learner knew.
- If the revision affects a concept the learner was already tested on, proactively offer a re-quiz on that concept.
- Review dates and scores in `progress.md` stay unchanged until the re-quiz happens.

## Minimal Revision Example

Learner asked 3 questions about `*` vs `+` in one conversation → revise only that section.

Before (`chapters/04-quantifiers.md`, section "`+` — one or more"):
```
`+` works like `*`.
```
After:
```
`+` requires at least one occurrence: `ab+c` matches `abc` but not `ac`.
Compare `*`, which allows zero — `ab*c` matches both.
```
log.md: `- 2026-04-30 — Revised chapters/04-quantifiers.md: expanded "+ — one or more" with a contrast example (learner confusion pattern)`

## What NOT to Do

- Do not revise a chapter just because a newer conversation has "better" explanations. Only revise when there is a concrete problem.
- Do not expand the concept budget without updating `syllabus.md` first.
- Do not delete sections that quizzes depend on without updating those quizzes.
- Do not change chapter numbers or filenames. Renaming a chapter file breaks all cross-links across the wiki.
