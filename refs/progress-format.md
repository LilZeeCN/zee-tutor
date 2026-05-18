# Progress Format Specification

`progress.md` is a dashboard that tracks the learner's journey through the course. It must be readable by both the learner and the AI tutor across conversations.

## File Structure

```markdown
# Progress Dashboard
- Course: {course title}
- Goal: exam | understanding | engineering | balanced
- Started: YYYY-MM-DD
- Chapters completed: {read count}/{total}

## Chapter Status
| Ch | Topic | Read | Quiz | Score | Next Review |
|----|-------|------|------|-------|-------------|
| 01 | {topic} | ✅ | ✅ | 5/5 | — |
| 02 | {topic} | ✅ | ✅ | 3/5 | 2026-04-28 |
| 03 | {topic} | 🔲 | 🔲 | — | — |

## Concepts to Review
- Ch 02: {concept} ({reason})
- Ch 03: {concept} ({reason})

## Labs
| Lab | Title | Status | Review Date |
|-----|-------|--------|-------------|
| 1 | {title} | ✅ completed | 2026-04-22 |
| 2 | {title} | 🔲 not started | — |

## Projects
| Project | Title | Status | Milestones |
|---------|-------|--------|------------|
| 1 | {title} | 🔄 in progress | 2/4 done |
| 2 | {title} | 🔲 not started | 0/3 done |
```

## Marking Rules

### Chapter Read Status
Mark a chapter as `Read` (✅) only when **one** of these is true:
- The learner explicitly says they finished reading it.
- The learner passes the chapter quiz (score ≥ 3/5).
- The learner asks to mark it as read.

Do **not** infer `Read` from chapter generation alone. Generating a chapter does not mean the learner has read it.

`Chapters completed` counts chapters marked `Read`.

### Quiz Status
- ✅ = quiz taken and recorded.
- 🔲 = quiz not yet generated or not yet taken.
- Score is recorded separately from Read status.

### Lab / Project Status
- 🔲 = not started
- 🔄 = in progress
- ✅ = completed (review passed)
- ⚠️ = needs revision

Update status when the learner reports starting or completing work, or after a review.

## Spaced Repetition Rules

### Setting Review Dates
After a quiz:
- Score ≤ 4/5 → set `Next Review` = quiz date + 7 days.
- Score 5/5 → clear `Next Review` (marked as `—`).

### Re-review
When a chapter is re-quiz zed:
- Score ≥ 4/5 on second pass → clear `Next Review`. The concept is considered mastered.
- Score < 4/5 again → set `Next Review` = re-quiz date + 7 days. Add to `Concepts to Review` with specific weakness.

### Concepts to Review
Extract from quiz judgments marked ⚠️ or ❌. Format:
```
- Ch {NN}: {specific concept} (scored {judgment} on Q{N})
```

Remove an entry when the learner demonstrates understanding on re-quiz or in clarification chat.

## Spaced Repetition Algorithm

The algorithm escalates intervals for persistent weakness:

| Attempt | Score | Action |
|---------|-------|--------|
| 1st quiz | 5/5 | Mastered. Clear `Next Review`. |
| 1st quiz | ≤4/5 | Set `Next Review` = quiz date + 7 days. Add weak concepts to `Concepts to Review`. |
| Re-quiz | ≥4/5 | Mastered. Clear `Next Review`. Remove from `Concepts to Review`. |
| Re-quiz (2nd) | <4/5 | Set `Next Review` = re-quiz date + 14 days. Keep in `Concepts to Review`. |
| Re-quiz (3rd+) | <4/5 | Mark chapter as **needs re-study**. Suggest the learner re-read the chapter before next quiz. Set `Next Review` = re-quiz date + 14 days. |

## Learner Stuck Detection

Watch for these signals across conversations:

| Signal | Threshold | Action |
|--------|-----------|--------|
| Same concept asked about in clarification | ≥3 questions on same section | Suggest chapter revision for that section |
| Same chapter quiz score persistently low | ≤3/5 on 2+ attempts | Mark chapter as **needs re-study**, suggest targeted re-read of weak sections |
| Same concept appears in `Concepts to Review` for >21 days | 21 days without resolution | Offer to generate a focused mini-quiz (3 questions) on just that concept |
| Lab submission fails review 2+ times | 2 reviews with ⚠️ | Check if the lab has a quality issue (per `refs/assignment-quality.md` review protocol) before attributing to learner |

## Course Completion Criteria

A course is **complete** when ALL of these are true:
1. All chapters marked `Read`.
2. All quizzes taken with no chapter scoring ≤2/5 on its latest attempt.
3. At least half of all labs marked ✅ completed.
4. At least one project marked ✅ completed (if the syllabus includes projects).

When the learner reaches completion:
- Update `progress.md`: add a `## Course Completion` section with date and summary stats (chapters read, avg quiz score, labs/projects completed).
- Append to `log.md`: `- YYYY-MM-DD — Course completed`.
- Offer to generate a **final review** (a synthesis quiz drawing from 3-5 chapters, or a brief essay connecting the course's key themes).

## Update Triggers

Update `progress.md` when:
- A quiz is completed (score, review date, concepts to review).
- A learner asks to mark a chapter as read.
- A lab or project is started or completed.
- A review reveals the learner has or hasn't understood a concept.
- Learner language preference changes mid-course.
