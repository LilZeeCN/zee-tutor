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
**Type:** concept | code-read | code-write | debug | compare | discrimination
**Concepts tested:** {1-2 specific concepts from syllabus Key Concepts} (KUD: {Know|Understand|Do})
**Question:** {The question, complete and unambiguous}

**Learner confidence:** High | Medium | Low (recorded before answering)
**Expected answer:** {Hidden until quiz is taken — the correct answer}

**Learner answer:** {Recorded verbatim after the learner answers}

**Judgment:** ✅ correct | ⚠️ partial | ❌ incorrect
**Note:** {Task-level feedback: what was right/wrong}
**Process note:** {For ⚠️/❌: what strategy went wrong and what to review. Blank for ✅.}

---
## Q2: ...
```

## Question Design Rules
1. 5 questions per quiz. Mix at least 3 different types.
2. At least 1 question must require the learner to write or trace code.
3. At least 1 question must test a misconception from the chapter's "Common Mistakes" section.
4. Questions test understanding, not memorization. "What does X do?" is weak. "What happens if you do X in situation Y, and why?" is strong.
5. Order: concept → application → edge case → synthesis.
6. Every question must list 1-2 specific concepts tested, matching the chapter's Key Concepts from `syllabus.md`. These map to the concept-level spaced repetition schedule in `refs/spaced-repetition.md`.
7. Each quiz must test at least 1 Know item (factual recall), at least 1 Understand item (application or transfer), and at least 1 Do item (skill demonstration). See `refs/kud-mapping.md`.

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

## Interleaved Quiz Format

Interleaved quizzes mix questions from 2-3 recently completed chapters. See `refs/quiz-enhancement.md` for the full design rules.

File naming: `notes/quiz-interleaved-{NN}.md`

```markdown
# Interleaved Quiz {NN}
- Source chapters: [[chapters/01-topic]], [[chapters/03-topic]], [[chapters/05-topic]]
- Date generated: YYYY-MM-DD
- Date taken: YYYY-MM-DD (or "not taken")
- Score: pending

{Questions follow the same format as single-chapter quizzes, with an additional **Source chapter:** field.}
```

Interleaved quizzes are generated every 3-4 chapters (configured in `syllabus.md`). They are formative — scores do not count toward chapter mastery but do update concept-level review schedules.

## Confidence Calibration

Before answering each question, the learner predicts their confidence (High/Medium/Low). After quiz completion, produce a calibration report:

```markdown
## Confidence Calibration
| Q | Topic | Predicted | Actual | Match? |
|---|-------|-----------|--------|--------|
| 1 | {concept} | High | ✅ | ✅ calibrated |
| 2 | {concept} | High | ❌ | ⚠️ overconfident |
| 3 | {concept} | Low | ✅ | ⚠️ underconfident |
```

Patterns to flag:
- Consistent overconfidence (High + incorrect on 2+ questions): illusion of competence. See `refs/quiz-enhancement.md`.
- Consistent underconfidence (Low + correct on 2+ questions): learner may know more than they think.

Record calibration patterns in `progress.md` under `## Confidence Calibration`.

## After Quiz Completion
1. Record all learner answers, judgments, confidence predictions, and calibration report in the quiz file.
2. Update `progress.md` with the score, concept-level review schedules per `refs/spaced-repetition.md`, and calibration patterns.
3. Append a log entry to `log.md`.
