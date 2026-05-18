# Quiz Format Specification

Quizzes are stored as markdown notes in `notes/quiz-{chapter-number}-{topic}.md`. They serve as both test instrument and learning record.

## File Structure

```markdown
# Quiz: {Chapter Title}
- Chapter: [[chapters/01-topic]]
- Date generated: YYYY-MM-DD
- Date taken: YYYY-MM-DD (or "not taken")
- Score: 4/5 (or "pending")

## Q1: {Short question title}
**Type:** concept | code-read | code-write | debug | compare
**Question:** {The question, complete and unambiguous}

**Expected answer:** {Hidden until quiz is taken — the correct answer}

**Learner answer:** {Recorded verbatim after the learner answers}

**Judgment:** ✅ correct | ⚠️ partial | ❌ incorrect
**Note:** {One sentence on what was right/wrong, or what to review}

---
## Q2: ...
```

## Question Design Rules
1. 5 questions per quiz. Mix at least 3 different types.
2. At least 1 question must require the learner to write or trace code.
3. At least 1 question must test a misconception from the chapter's "Common Mistakes" section.
4. Questions test understanding, not memorization. "What does X do?" is weak. "What happens if you do X in situation Y, and why?" is strong.
5. Order: concept → application → edge case → synthesis.

## Re-Quiz Rules

When re-quizzing a chapter (the learner is reviewing for spaced repetition or after a weak score):

1. **Do not reuse questions.** Generate a new quiz file: `notes/quiz-{NN}-{topic}-requiz-{M}.md`.
2. **Focus on weak concepts.** Check `progress.md` → `Concepts to Review` for that chapter. At least 2 of 5 questions must target concepts the learner previously scored ⚠️ or ❌ on.
3. **Difficulty escalation.** If the previous score was ≤3/5, the re-quiz should be the same difficulty. If the previous score was 4/5, the re-quiz may include harder application questions.
4. **Mark the file as re-quiz** in the header:
   ```markdown
   # Quiz: {Chapter Title} (Re-quiz {N})
   - Chapter: [[chapters/03-topic]]
   - Re-quiz of: [[notes/quiz-03-topic]]
   - Date generated: YYYY-MM-DD
   - Date taken: not taken
   - Score: pending
   ```
5. **After re-quiz completion**, update `progress.md` per the spaced repetition algorithm in `refs/progress-format.md`.

## Diagnostic Quiz (Course Initialization)

During course initialization, the tutor may offer a **diagnostic quiz** (3-5 questions) to validate the learner's claimed prior knowledge level. This is optional — use it when:
- The learner claims intermediate/advanced knowledge but the subject has well-defined prerequisites.
- The tutor is unsure where to start the learner.

Diagnostic quiz rules:
- 3-5 questions covering the first 2-3 chapters' core concepts.
- If the learner scores ≥4/5, skip those chapters and start from the first chapter whose concepts they don't know.
- If the learner scores ≤2/5, start from Ch 01.
- Save to `notes/diagnostic.md`. Do not count toward `progress.md` quiz scores.
- Append to `log.md`: `- YYYY-MM-DD — Diagnostic quiz: {score}/5 — starting at Ch {N}`.

## After Quiz Completion
1. Record all learner answers and judgments in the quiz file.
2. Update `progress.md` with the score and any concepts needing review.
3. Append a log entry to `log.md`.
