# Quiz Format Specification

Quizzes are both assessment instruments and learning records. File names are owned by `index-format.md`; review scheduling is owned by `spaced-repetition.md`. Validate questions and answer keys using `content-evidence.md`.

## Format

```markdown
# Quiz: {chapter title}
- Chapter: [[chapters/01-topic]]
- Date generated: YYYY-MM-DD
- Date taken: not taken
- Status: not started
- Score: pending
- Conditions: not recorded

> Answer in chat before reading this file's answer key.

## Q1: {title}
**Type:** concept | code-read | code-write | debug | compare | discrimination | application | proof | analysis
**Concepts tested:** {1–2 concepts matching the syllabus} (KUD: Know|Understand|Do)
**Transfer:** yes | no
**Question:** {complete prompt with inputs and assumptions}
**Expected answer:** {solution and essential grading criteria; allow equivalent correct approaches}
**Learner confidence:** not provided
**Learner answer:** pending
**Assistance:** none | {hints, open-book access, or other assistance actually used}
**Judgment:** pending
**Note:**
**Process note:**

---
## Q2: {title}
```

There are five questions, numbered Q1–Q5. Translate learner-facing fields using the fixed anchors below; values such as KUD tags and file names stay stable. The answer key is visible in a local file. Do not promise hidden answers.

| English field | 中文固定译名 |
|---|---|
| Chapter | 章节 |
| Date generated | 生成日期 |
| Date taken | 作答日期 |
| Status | 状态 |
| Score | 分数 |
| Conditions | 作答条件 |
| Re-quiz of | 重测来源 |
| Type | 题型 |
| Concepts tested | 考查概念 |
| Transfer | 迁移题 |
| Question | 题目 |
| Expected answer | 参考答案 |
| Learner confidence | 作答信心 |
| Learner answer | 学习者回答 |
| Assistance | 提示与帮助 |
| Judgment | 判定 |
| Note | 反馈 |
| Process note | 思路反馈 |
| Confidence Calibration (H2) | 信心校准 |

For other languages retain these English field labels so machine checks remain available; translate the content. Required field omissions produce errors rather than silent loss of checks.

## Design and Scoring

- Use five questions covering at least one Know, Understand, and Do item; usually mix three task types.
- For programming, include code writing or tracing. For non-code subjects, replace that with an observable application: a calculation, proof, interpretation, argument, sentence, or analysis. Do not inject programming into an unrelated subject.
- Include a realistic misconception check. Order from foundations to application and transfer; do not test unexplained prerequisites.
- A novel transfer question uses a new situation requiring the target principle, not a wording-only variation of a worked answer. Mark it explicitly.
- ✅ means substantively correct under the question's assumptions; ⚠️ means a specific essential element is wrong/missing; ❌ means incorrect or explicitly submitted blank.
- Score = number of ✅ judgments out of 5. Do not demand the answer key's exact wording, penalize a valid alternative, or infer missing understanding from hesitation alone. Explain the specific missing criterion for ⚠️.
- Partial/incorrect items identify concepts to review. Assisted correct answers keep their honest correctness judgment and assistance record but cannot establish independent mastery.
- If the key is wrong or a prompt is ambiguous, record the defect and offer a replacement item/attempt; preserve historical answers.

## Run, Save, Resume

Show each question before inviting the answer and optional confidence rating in the same turn. Confidence is optional; never block progress to obtain it. Save each answer verbatim before asking the next question.

During an attempt set Status to `in progress` / `进行中`, keep Date taken as `not taken` / `未完成`, and Score as `pending` / `待定`. Do not schedule an unfinished quiz. On resume use the first unanswered question, preserving existing responses. A request to stop/pause is not submission.

On explicit submission, record the completion date, Status `completed` / `已完成`, all five judgments, the computed score, and conditions (`independent` / `独立作答`, or a description of assistance). Explicitly skipped questions may be graded blank; unasked questions require the learner's explicit choice to submit them blank. Never invent an answer.

After grading, add a Confidence Calibration section, update progress/index, append the event with the note path, and lint. A requested quiz/review authorizes these records.

## Re-Quizzes

Create `notes/quiz-NN-slug-requiz-NN.md`, with a `Re-quiz of` link to the initial assessment. Never reuse completed files or overwrite responses.

Use five fresh questions. If weak concepts exist, at least two questions should target them. If none exist, sample core concepts and transfer. Include at least one new transfer question. Keep difficulty comparable after a low score; offer scaffolding as separate practice if needed. Evaluate delayed mastery by `spaced-repetition.md`, not one full score.

## Diagnostics

Optional 3–5 questions covering prerequisite concepts. Record the actual denominator: a three-question diagnostic scores x/3, not x/5. Interpret coverage and errors as well as the correct fraction: ≥80% supports considering placement ahead; ≤40% suggests foundational review; intermediate results need targeted checking. A small diagnostic cannot certify untested chapters.

Save `notes/diagnostic-NN.md`. Keep the Q headings, prompts, actual answers, judgments, date, and score; KUD balance is optional for this placement check. Record the placement decision and demonstrated prerequisites. Index the note and append a diagnostic event with `event: diagnostic`, `score`, `total`, `start_chapter`, and `note` per `index-format.md`. It must not update chapter quiz scores, mastery, or review dates.

## Confidence Calibration

This is qualitative feedback from a small sample, not a validated psychological diagnosis. Compare the learner's optional confidence with observed performance; do not claim the act of rating necessarily improves accuracy.

| Observation | Feedback |
|---|---|
| High + partial/incorrect on multiple questions | Possible overconfidence on these targets; suggest retrieval checks |
| Low + correct on multiple questions | Possible underconfidence; confirm with a fresh independent application |
| Medium ratings throughout | Insufficient evidence for a calibration pattern |
| Missing ratings or only one mismatch | Insufficient evidence; report what was observed |

Use a compact table of question, confidence, result, and interpretation. Missing ratings remain “not provided”; they are not wrong answers. With no ratings, the report can simply state that calibration was not assessed. Update progress with an observation, not a personality label.

Do not infer understanding merely because confidence and correctness happen to agree on one item. Feedback follows `feedback-levels.md`.
