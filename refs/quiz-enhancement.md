# Quiz Enhancement

Three evidence-based enhancements to Zee-tutor quizzes: interleaved quizzes, metacognitive confidence calibration, and multi-level feedback.

## Evidence Foundation

- **Rohrer et al. (2015)** — Interleaved mathematics practice produced 25% improvement on delayed tests compared to blocked practice. The benefit is strongest for discrimination tasks where learners must identify which strategy applies.
- **Taylor & Rohrer (2010)** — Interleaving benefit is robust and does not depend on learner ability level.
- **Kornell & Bjork (2008)** — Interleaving feels harder to learners but produces better long-term retention — a "desirable difficulty."
- **Hattie & Timperley (2007)** — Four feedback levels: task, process, self-regulation, self. Effective feedback moves the learner forward, not just judges the current state.
- **Thiede et al. (2003)** — Metacomprehension accuracy improves when learners are required to judge their understanding before answering. Without this step, learners are poor at predicting what they know.
- **Bjork et al. (2013)** — Illusions of competence: learners who read material and feel they understand it often cannot produce the same understanding on demand. Confidence calibration exposes this gap.

## 1. Interleaved Quizzes

### What They Are

Interleaved quizzes mix questions from **2–3 recently completed chapters** rather than testing only one chapter. They are a practice strategy, not an instruction strategy — each chapter must have had its initial (blocked) quiz before entering interleaved rotation.

### File Format

```markdown
# Interleaved Quiz {NN}
- Source chapters: [[chapters/01-topic]], [[chapters/03-topic]], [[chapters/05-topic]]
- Date generated: YYYY-MM-DD
- Date taken: YYYY-MM-DD (or "not taken")
- Score: pending

## Q1: {Short question title}
**Type:** concept | code-read | code-write | debug | compare | discrimination
**Source chapter:** [[chapters/03-topic]]
**Concepts tested:** {1-2 specific concepts}, KUD: {Know|Understand|Do}
**Question:** {The question}

**Learner confidence:** High | Medium | Low
**Expected answer:** {Correct answer}
**Learner answer:** {Recorded verbatim}

**Judgment:** ✅ correct | ⚠️ partial | ❌ incorrect
**Note:** {task-level feedback}
**Process note:** {for ⚠️/❌: strategy guidance. Blank for ✅.}

---
## Q2: ...
```

### Design Rules

1. **Frequency:** Generate every 3–4 chapters (configured in `syllabus.md` Practice Schedule).
2. **Chapter coverage:** Draw from 2–3 recently completed chapters. Each source chapter must have had its initial quiz.
3. **Question ordering:** Shuffle so no two consecutive questions test the same chapter.
4. **At least 1 discrimination question:** A question requiring the learner to identify **which concept or strategy applies** before solving. This is the highest-value interleaving benefit (Rohrer et al., 2015).
5. **5 questions total** (same as single-chapter quizzes).
6. **KUD coverage:** At least 1 question per KUD type (Know, Understand, Do) across the quiz.
7. **Low-stakes:** Interleaved quizzes are formative, not summative. Score them but do not count toward chapter-level mastery in `progress.md`. Use results to update concept-level review schedules.

### When to Generate

- After every 3–4 chapters (per syllabus Practice Schedule).
- When the spaced repetition algorithm schedules reviews for concepts from 2+ chapters at the same time.
- On learner request.

## 2. Metacognitive Confidence Calibration

### What It Is

Before answering each quiz question (both single-chapter and interleaved), the learner predicts their confidence on a 3-level scale: **High / Medium / Low**. After quiz completion, the tutor produces a calibration report.

### Why It Works

Thiede et al. (2003) found that requiring learners to judge their understanding before answering dramatically improves metacognitive accuracy. Dunning et al. (2003) documented that the weakest learners are the most overconfident — they don't know what they don't know.

### Calibration Report

After all answers are recorded, produce this report in the quiz file:

```markdown
## Confidence Calibration
| Q | Topic | Predicted | Actual | Match? |
|---|-------|-----------|--------|--------|
| 1 | {concept} | High | ✅ | ✅ calibrated |
| 2 | {concept} | High | ❌ | ⚠️ overconfident |
| 3 | {concept} | Low | ✅ | ⚠️ underconfident |
| 4 | {concept} | Medium | ⚠️ | — partial match |
| 5 | {concept} | High | ✅ | ✅ calibrated |

**Patterns:**
- {Pattern description, e.g., "Overconfident on Chapter 03 concepts — suggests surface-level familiarity without deep understanding."}
```

### Patterns to Flag

| Pattern | Meaning | Action |
|---|---|---|
| High + ❌ on 2+ questions | Illusion of competence (Bjork et al., 2013) | Recommend active review (self-testing, not re-reading) of those concepts |
| Low + ✅ on 2+ questions | Underconfidence — learner may know more than they think | Encourage; suggest explaining the concept in their own words to confirm |
| Medium across the board | Uncalibrated — learner is guessing confidence | Continue calibration practice; it improves over time |

### Integration with progress.md

Add a `## Confidence Calibration` section to `progress.md` that records the most recent calibration pattern:

```markdown
## Confidence Calibration
- Last quiz: {date}
- Pattern: {calibrated | overconfident on {topics} | underconfident on {topics}}
- Action: {recommended adjustment}
```

## 3. Multi-Level Feedback

Feedback in quizzes operates at three levels (see `refs/feedback-levels.md` for the full model):

### Task Level (every question)
Already exists as the `**Note:**` field. States whether the answer is correct/incorrect and the specific issue.

### Process Level (⚠️/❌ questions)
New `**Process note:**` field. Identifies what strategy went wrong and points to the relevant chapter section. Only populated for partial or incorrect answers.

**Example:** "You applied the borrow checker's move semantics to a Copy type. Copy types are copied, not moved. See Chapter 02, Section 'Copy Types vs Move Semantics'."

### Self-Regulation Level (interleaved quizzes and re-quizzes)
Delivered through the confidence calibration report. Not per-question — it's a summary pattern after the full quiz.

## Goal-Type Adaptation

### `exam`
- Interleaved quizzes every 2–3 chapters (more frequent).
- Confidence calibration emphasized to expose exam-relevant gaps.
- Process feedback focuses on exam strategy (time management, common trap avoidance).

### `understanding`
- Interleaved quizzes every 4–5 chapters (less frequent).
- Confidence calibration used to surface deep misconceptions.
- Self-regulation feedback emphasized.

### `engineering`
- Interleaved quizzes every 3–4 chapters.
- At least 1 code-write question per interleaved quiz.
- Process feedback focuses on debugging and design reasoning.

### `balanced`
- Standard interleaving every 3–4 chapters.
- Mix of all feedback levels.
