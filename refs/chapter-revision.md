# Chapter Revision Specification

When a chapter is found to be unclear, incomplete, or factually wrong, it must be revised. This spec governs how revisions happen without breaking the rest of the wiki.

## When to Revise

| Trigger | Initiator | Scope |
|---------|-----------|-------|
| Learner repeatedly confused by the same section in clarification chat | Tutor detects pattern (≥2 conversations on same section) | Section-level |
| Learner explicitly says "this chapter is unclear" or "revise this section" | Learner | Section-level or full chapter |
| Factual error discovered | Either party | Targeted fix |
| Forward-reference violation (uses concept from future chapter without note) | Tutor or lint | Targeted fix |
| Post-quiz reveals systematic misunderstanding tied to chapter quality | Tutor | Section-level |

Do NOT revise a chapter just because the learner didn't read it carefully. Revision is for durable problems with the chapter itself.

## Revision Procedure

1. **Read the current chapter** and identify the exact sections to change.
2. **Read `syllabus.md`** to verify the revision stays within the chapter's concept budget. A revision must not silently expand the concept budget.
3. **Revise the target sections.** The rest of the chapter stays unchanged. Do not rewrite the whole chapter unless the problems are pervasive (≥40% of sections need work).
4. **Re-check quality** against `refs/chapter-format.md`. Every revised section must pass the same quality bar as a new chapter: Thinking blocks, contrast arguments, pattern extraction, runnable code.
5. **Update cross-links** if any heading names changed. Other chapters or quizzes may link to anchors in this chapter.
6. **Update `index.md`** — add a revision note: change the date, append "(revised YYYY-MM-DD)" to the summary if the revision is substantial.
7. **Append to `log.md`** — e.g. `- 2026-04-30 — Revised chapters/03-ownership.md: expanded "Why Move" section, added contrast with C++ shared_ptr`.
8. **Check dependent quizzes** — if the revision changes any content that a quiz question tests, review the quiz. If the quiz question is now inaccurate, regenerate that question. Do not regenerate the entire quiz unless ≥2 questions are affected.

## Scope Rules

### Section-Level Revision (default)
- Change one or more H2 sections.
- Keep all other sections, the opening hook, and the Key Takeaways unchanged unless they directly reference revised content.
- Minimum change principle: fix the problem, don't refactor adjacent text.

### Full-Chapter Revision (rare)
- Use only when ≥40% of sections need work or the chapter's concept budget has shifted.
- Must re-read the previous and next chapter to ensure continuity is preserved.
- Must re-pass all quality checks in `refs/chapter-format.md`.

## What NOT to Do

- Do not revise a chapter just because a newer conversation has "better" explanations. Only revise when there is a concrete problem.
- Do not expand the concept budget without updating `syllabus.md` first.
- Do not delete sections that quizzes depend on without updating those quizzes.
- Do not change chapter numbers or filenames. Renaming a chapter file breaks all cross-links across the wiki.
