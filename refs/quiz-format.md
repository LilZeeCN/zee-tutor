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

## After Quiz Completion
1. Record all learner answers and judgments in the quiz file.
2. Update `progress.md` with the score and any concepts needing review.
3. Append a log entry to `log.md`.
