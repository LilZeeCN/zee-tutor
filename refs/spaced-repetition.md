# Spaced Repetition Algorithm

Evidence-based expanding-interval spaced repetition with concept-level granularity, difficulty adjustment, and maintenance reviews.

## Evidence Foundation

- **Cepeda et al. (2006)** — Meta-analysis of 254 studies: optimal review gap is approximately 10–20% of the desired retention interval; expanding intervals outperform equal intervals for long-term retention.
- **Ebbinghaus (1885/1913)** — Forgetting curve: memory decays exponentially, with approximately 70% lost within 24 hours without review. Expanding retrieval interrupts this decay at increasingly longer intervals.
- **Kornell & Bjork (2008)** — Spacing feels less effective to learners but produces significantly better retention than massed practice. This is a "desirable difficulty."
- **Carpenter et al. (2012)** — Expanding retrieval schedules improve long-term retention over massed practice, and benefits increase with the length of the retention interval.

## Interval Schedule

### Standard Track

| Review Round | Interval | Cumulative Days | Trigger |
|---|---|---|---|
| Initial quiz | — | — | Chapter quiz completed |
| Review 1 | +3 days | 3 | Score below mastery on any concept |
| Review 2 | +7 days | 10 | Still below mastery |
| Review 3 | +14 days | 24 | Still below mastery |
| Review 4 | +30 days | 54 | Still below mastery |
| Review 5+ | +60 days | 114+ | Continued review |

### Fast Track (score ≤ 2/5 on initial quiz)

| Review Round | Interval | Cumulative Days | Trigger |
|---|---|---|---|
| Initial quiz | — | — | Score ≤ 2/5 |
| Review 0 | +1 day | 1 | Same-day or next-day re-study prompt |
| Review 1 | +3 days | 4 | Re-enter standard track at Round 1 |

### Mastery Track (score 5/5 on initial quiz)

| Review | Interval | Trigger |
|---|---|---|
| Maintenance 1 | +30 days from quiz date | All concepts mastered |
| Maintenance 2 | +60 days | Previous maintenance passed |
| Maintenance 3+ | Every +60 days until course completion | Previous maintenance passed |

If any maintenance review is failed, the concept drops back to **Review Round 2** of the standard track (interval: +7 days).

## Concept-Level Granularity

Track review schedules at the individual concept level, not the whole chapter.

### How It Works

1. Each quiz question maps to **1–2 specific concepts** listed in the chapter's Key Concepts (from `syllabus.md`).
2. The `Concepts to Review` table in `progress.md` tracks each concept independently with its own `Review Round` and `Next Review` date.
3. Different concepts within the same chapter can be on different review schedules.
4. When **all** concepts in a chapter reach mastery, the chapter's overall `Next Review` is cleared and the chapter enters the maintenance track.

### Concept Mapping Rules

- The quiz file's `**Concepts tested:**` field (see `refs/quiz-format.md`) provides the mapping.
- A concept is considered "mastered" when it is scored correctly in a quiz (full mark on the question testing it).
- A concept is "weak" when the question testing it is scored partial (⚠️) or incorrect (❌).
- When re-quizzing, at least 2 of 5 questions must target previously weak concepts (existing rule from `refs/quiz-format.md`).

## Difficulty-Adjusted Intervals

Adjust intervals based on question type and performance:

| Performance | Interval Adjustment |
|---|---|
| Score 5/5 on first attempt | Enter mastery track immediately (+30 days) |
| Score 4/5 on first attempt | Standard track starting at +3 days |
| Score ≤ 2/5 on first attempt | Fast track: +1 day, then re-enter standard at +3 days |
| Question type: synthesis or edge case | Associated concept gets +2 day bonus on interval |
| Question type: concept or code-read | Standard interval (no adjustment) |

**Rationale:** Synthesis and edge-case questions test higher-order thinking. The concepts they test require longer consolidation time before effective retrieval (Cepeda et al., 2006: optimal gap increases with material complexity).

## Maintenance Reviews

Concepts that reach mastery (scored correctly on initial quiz) are not "done." They enter a maintenance track to prevent long-term decay.

### What a Maintenance Review Is

- A **single question** on the concept, drawn from a **different question type** than the original quiz question.
- Not a full quiz — just one retrieval attempt.
- Low-stakes: no score recorded in progress.md, only a pass/fail judgment.

### When to Trigger

- Check `progress.md` at the start of every conversation: if any maintenance review date has passed, offer the review.
- Do not block new chapter generation on maintenance reviews — offer them as a warm-up activity.

### If Failed

- The concept drops back to **Review Round 2** of the standard track (interval: +7 days).
- Add the concept back to `Concepts to Review` in `progress.md`.
- The learner should re-read the relevant chapter section before the next review.

### If Passed

- Schedule the next maintenance review at the next interval (+60 days).
- No further action needed.

## Integration Points

This algorithm affects these files:

- **`refs/progress-format.md`**: Chapter Status table gains a `Maintenance` column; Concepts to Review table gains `Review Round` and `Next Review` columns.
- **`refs/quiz-format.md`**: Each question gains a `Concepts tested` field for concept-level mapping.
- **`SKILL.md`**: Mode 3 (REVIEW) must check maintenance reviews at conversation start and schedule concept-level review dates.
