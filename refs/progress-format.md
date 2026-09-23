# Progress Format Specification

`progress.md` is a dashboard that tracks the learner's journey through the course. It must be readable by both the learner and the AI tutor across conversations.

All review-date and interval **numbers** are owned by `refs/spaced-repetition.md` — this file only defines where they are recorded.

## File Structure

```markdown
# Progress Dashboard
- Course: {course title}
- Goal: exam | understanding | engineering | balanced (authoritative copy lives in syllabus.md)
- Started: YYYY-MM-DD
- Last updated: YYYY-MM-DD
- Chapters completed: {read count}/{total}

## Chapter Status
| Ch | Topic | Read | Quiz | Score | Next Review | Maintenance |
|----|-------|------|------|-------|-------------|-------------|
| 01 | {topic} | ✅ | ✅ | 5/5 | 2026-04-23 | — |
| 02 | {topic} | ✅ | ✅ | 3/5 | 2026-04-28 | — |
| 03 | {topic} | 🔲 | 🔲 | — | — | — |

## Concepts to Review
| Ch | Concept | Last Quiz | Judgment | Review Round | Next Review |
|----|---------|-----------|----------|--------------|-------------|
| 02 | {concept} | Q3 | ❌ | Round 1 | 2026-04-23 |
| 03 | {concept} | Q2 | ⚠️ | Round 2 | 2026-05-01 |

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

### Structural Anchors for Non-English Courses

`scripts/lint.py` parses this file by matching the `## Chapter Status` heading and the `Next Review` / `Maintenance` column names. Translate headings and labels with the fixed anchors below. Missing required anchors are reported as errors; they do not silently disable validation:

| English anchor | 中文课程固定译名 |
|---|---|
| `## Chapter Status` | `## 章节状态` |
| `Next Review` (column) | `下次复习` |
| `Maintenance` (column) | `维护` |
| `Read` (column) | `已读` |
| `Quiz` (column) | `测验` |
| `Score` (column) | `分数` |
| `Chapters completed` (metadata) | `已读章节` |
| `Last updated` (metadata) | `最后更新` |

Other headings translate freely. Keep these fixed labels in English for languages not listed here; translate their values. Column order may vary, but the chapter number remains the first cell.

### Field Definitions

- **Last updated:** the date of the most recent change to this file. Update it on every write.
- **Score:** the chapter's **latest** quiz or re-quiz score. Earlier attempts remain in the quiz files and `log.md`; this column shows only the most recent.
- **Next Review / Maintenance:** dates computed per `refs/spaced-repetition.md` (Retrieval-v2 Schedule and Maintenance sections). A chapter has a `Maintenance` date only after the applicable policy's confirmation criteria; `Next Review` and `Maintenance` are never both set.
- **Concepts to Review:** one row per weak concept (question judged ⚠️/❌), populated per the Weak Concepts rules in `refs/spaced-repetition.md`. This table is the only format for weak concepts — do not use bullet lists.

## Marking Rules

### Chapter Read Status
Mark a chapter as `Read` (✅) only when **one** of these is true:
- The learner says they finished reading it.
- The learner **passes** the chapter quiz.
- The learner asks to mark it as read.

**Optional micro-check:** offer one or two retrieval questions when helpful. Reading and retrieval are different observations: record reported reading even when the learner declines or struggles. Offer targeted help without claiming mastery or inventing a quiz score.

**Passing** is defined as a quiz score ≥ 3/5. This is the authoritative definition — other files (e.g. project prerequisites) reference it.

Do **not** infer `Read` from chapter generation alone. Generating a chapter does not mean the learner has read it.

`Chapters completed` counts chapters marked `Read`.

### Quiz Status
- ✅ = quiz taken and recorded.
- 🔲 = quiz not yet generated or started.
- 🔄 = attempt in progress; its score is pending. Preserve an earlier completed score separately if this is an unfinished re-quiz.
- Score is recorded separately from Read status.

### Lab / Project Status
- 🔲 = not started
- 🔄 = in progress
- ✅ = completed (review passed)
- ⚠️ = needs revision

Update status when the learner reports starting or completing work, or after a review.

## Review Scheduling

After every quiz, re-quiz, or maintenance review, update `Next Review`, `Maintenance`, and `Concepts to Review` per the tables in `refs/spaced-repetition.md`. Do not duplicate the numbers here or improvise intervals.

## Learner Stuck Detection

Watch for these signals:

| Signal | Threshold | Action |
|--------|-----------|--------|
| Same section asked about repeatedly in clarification | ≥3 questions on the same section within a single conversation | Suggest chapter revision for that section (same threshold as `refs/chapter-revision.md`) |
| Same chapter quiz score persistently low | ≤3/5 on 2+ attempts | Mark chapter as **needs re-study**, suggest targeted re-read of weak sections |
| Same concept in `Concepts to Review` for >21 days | 21 days without resolution | Offer a re-quiz for that chapter focused on the stale concept |
| Lab submission fails review 2+ times | 2 reviews with ⚠️ | Check if the lab has a quality issue (per `refs/assignment-quality.md` review protocol) before attributing to learner |

## Confidence Calibration

Record the most recent calibration pattern in this section:

```markdown
## Confidence Calibration
- Last quiz: {date}
- Pattern: {observations on these targets | insufficient evidence | not assessed}
- Action: {recommended adjustment}
```

Update after each quiz. Calibration rules, the report format, and the patterns to flag are owned by the "Confidence Calibration" section of `refs/quiz-format.md`.

## Course Completion Criteria

A course is **complete** when ALL of these are true:
1. Required chapters are read, or prerequisite coverage is documented by reviewed equivalent work/diagnostic placement. Record exemptions with their evidence; do not mark unread chapters read.
2. Required chapter assessments are passed (≥3/5) or an explicitly recorded equivalent assessment demonstrates the same targets.
3. All practice designated required in the syllabus is completed. Optional stretch work does not block completion. For existing syllabi without required/optional labels, preserve the original completion contract rather than silently adding obligations.
4. The syllabus's terminal skills have actual assessment evidence; otherwise report which evidence is still missing.

For legacy courses using the old contract, retain its half-of-labs and one-project requirement until the learner agrees to change it. Course completion describes finishing the agreed work, not permanent mastery.

When the learner reaches completion:
- Update `progress.md`: add a `## Course Completion` section with date and summary stats (chapters read, avg quiz score, labs/projects completed).
- Append to `log.md`: `- YYYY-MM-DD — Course completed`.
- Offer to generate a **final review** (a synthesis quiz drawing from 3-5 chapters, or a brief essay connecting the course's key themes).

## Update Triggers

Update `progress.md` when:
- A quiz or re-quiz is completed (score, review dates, concepts to review, calibration).
- A maintenance review is passed or failed (dates per `refs/spaced-repetition.md`).
- An interleaved review reveals a clear strength/weakness **and the learner asks to record it**.
- A learner reports finishing or asks to mark a chapter as read.
- A lab or project is started or completed, or a milestone count changes.
- A requested chapter revision affects concepts the learner has been quizzed on.
- A diagnostic quiz sets the starting chapter — leave skipped chapters 🔲 and add a `- Starting chapter: Ch {NN} (diagnostic)` line under the header.
- Learner language preference changes mid-course.

## Assessment Consistency

The latest completed quiz/re-quiz note supports the chapter score; the log records its completion and scheduling policy. Diagnostics and unfinished attempts cannot replace that score. Keep Next Review and Maintenance mutually exclusive. If an old note is missing, report the missing evidence instead of manufacturing learner answers. The checker verifies arithmetic and records, not semantic mastery.
