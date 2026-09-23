# Review Scheduling and Mastery Evidence

This file owns review intervals and thresholds. They are transparent heuristics, not a personalized forgetting model or proof of optimal learning. Evidence limits and primary references are in `content-evidence.md`.

## Records and Compatibility

New completed assessments use the structured event in `index-format.md` with `"policy":"retrieval-v2"`. It records the actual quiz, date, score, independence, and transfer evidence. Dates are recorded per chapter in progress; weak concepts tell the tutor what to review.

Preserve historical events and dates. Untagged old quiz logs use the legacy policy below; they do not acquire stronger mastery evidence retroactively. A new v2 event changes scheduling from that event onward. Never migrate scores or add independent/transfer claims to old attempts by inference. If old records are incomplete or contradictory, report the gap; do not invent a repair.

## Retrieval-v2 Schedule

A **qualifying full attempt** is a completed five-question quiz/re-quiz with all five correct, answered independently (no hints, answer-key access, or open-book aid), including a novel transfer question. The learner's actual work must support both independence and transfer; an unverified flag is not evidence.

| Completed assessment | Next action |
|---|---|
| Initial quiz, 4/5 or 5/5 | Next Review = date + 3 days; a first full score is provisional |
| Initial quiz or re-quiz, 0–3/5 | Next Review = date + 1 day; offer targeted support |
| Re-quiz, 4/5 | Next Review = date + 7, then +14, then +30 days for consecutive 4/5 re-quizzes; cap at 30 |
| Re-quiz, 5/5 without delayed confirmation | Next Review = date + 7 days |
| Re-quiz, 5/5 with delayed confirmation below | Clear Next Review; Maintenance = date + 30 days |

**Delayed confirmation:** two qualifying full attempts at least 7 calendar days apart, the latest a re-quiz. An additional qualifying success before day 7 does not erase the earlier evidence. A partial/incorrect/assisted completed attempt between them resets this evidence sequence; pausing an unfinished attempt does not. Both events must explicitly use v2 and reference completed assessment notes. This is evidence of successful delayed retrieval on the sampled targets, not a guarantee of permanent or exhaustive mastery.

For a five-question re-quiz, use fresh questions and include a transfer situation not worked through in the chapter. Target weak concepts when they exist; otherwise sample central concepts and transfer. Assistance still supports learning and gets an honest score, but does not establish independent mastery.

## Maintenance

Use two brief fresh prompts: one core retrieval and one transfer/application. Both must be answered correctly without assistance to pass. Record questions, verbatim responses, judgments, and conditions in the log event's readable text; the machine event records the outcome. Do not assign a fictitious /5 score.

- Pass: next Maintenance = date + 60 days.
- Fail or assistance needed: clear Maintenance; Next Review = date + 3 days, restore the missed concept and offer targeted practice.
- An incomplete session has no final pass/fail and does not change the schedule.
- Maintenance is eligible only after a chapter entered maintenance. An unsolicited check beforehand is practice, not a maintenance event.

Offer due reviews as a warm-up; do not block new chapters. No automatic notification or background scheduling is implied. After course completion, let the learner choose whether to keep reviewing.

## Weak Concepts

Map each partial/incorrect answer to the question's specific concepts. Remove a concept only after a later relevant answer demonstrates it independently; mere hints or reading do not clear it. Use one row per chapter/concept with the latest relevant quiz and judgment. No weakness should be inferred from vocabulary choice, low confidence alone, or an invalid question.

## Legacy Policy (historical events only)

- Initial 5/5 or any re-quiz 5/5: Maintenance = date + 30 days.
- Initial 4/5: Next Review = date + 3 days.
- Re-quiz 4/5: consecutive intervals +7, +14, +30 days.
- Any 0–3/5: Next Review = date + 1 day.
- Legacy maintenance pass: +60 days; fail: Next Review +7 days.

These rules reproduce old scheduling, not stronger mastery claims. Legacy maintenance without a clear pass/fail cannot be recomputed; report that limitation. Do not silently guess an outcome or continue an old interval sequence through an unknown maintenance event.
