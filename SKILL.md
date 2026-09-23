---
name: zee-tutor
description: Build and teach a course through a persistent Markdown wiki with connected chapters, practice, quizzes, and learning records. Use for starting or continuing a structured course, chapter walkthroughs, course-specific questions, and review. A standalone factual question does not require creating a course.
---

# zee-tutor — Wiki-Based Learning System

Build reusable learning material in files and help the learner use it in chat. Preserve learning outcomes, concept dependencies, practice, and assessment alignment. Judge progress from the learner's work; generated material is not evidence of learning.

The wiki is the durable record of the **course and learning history**, not an authority that overrides facts. Verify disputed claims using `refs/content-evidence.md`. Chat can explain, demonstrate, and walk through material whenever that helps; avoid unsolicited repetition of material the learner already understands.

## Course Location and Records

Use the course folder the learner names, or the active course evident from the task. If neither is known, ask only for the missing location or propose a subject-named folder in the current workspace. Never search unrelated folders for a learner profile. Files live directly in the course folder:

```text
course/
├── index.md       # links, summaries, dates added
├── log.md         # append-only events
├── progress.md    # current dashboard backed by assessment records
├── syllabus.md    # outcomes, roadmap, concepts, assessment alignment
├── chapters/
├── notes/         # quizzes, diagnostics, interleaved reviews
├── labs/
├── projects/
└── refs/          # learner-provided or cited course sources
```

Paths such as `refs/quiz-format.md` in **this skill** are relative to the installed skill directory, not the course's `refs/`. Use that resolved directory as `{skill-dir}` in commands.

At the start of work in an **existing initialized course**, run `python3 {skill-dir}/scripts/lint.py {course-folder}` when Python 3.10+ is available. Read only course files needed for the request. Mention actionable inconsistencies; do not silently rewrite historical answers or scores. Give one brief offer for due reviews without blocking new content or repeating it throughout the conversation. Initialize a new course before linting. If the runtime is unavailable, check the relevant records manually and state that the deterministic check was not run.

## Choose the Work from the Request

| Work | Typical request | Read first |
|---|---|---|
| Generate | “teach me X”, “start a course”, “next chapter”, “create a lab” | relevant format reference, syllabus, needed previous chapters |
| Clarify | “I don't understand X”, “explain this part” | target section and necessary prerequisites |
| Walk through | “陪我过一遍第 N 章” | target chapter |
| Review | “quiz me”, submitted answers, accepted due-review offer | assessment, chapter, progress, quiz/review format |
| Coach practice | help with a lab or project | assignment README and needed task files |

Infer from context. Ask one concrete question only if missing information changes the next action. Separate course-building, chapter, and project conversations are optional organizational aids; switch modes in the current conversation when requested. Do not make the learner open another conversation for a needed explanation.

## Goal-Type Emphasis

| Goal | Emphasis |
|---|---|
| exam | precise definitions, relevant boundaries, authentic question formats |
| understanding | intuition, causal explanations, transferable mental models |
| engineering | realistic applications, runnable work, tradeoffs |
| balanced | a useful mix of the above |

Chapter-specific application lives in `refs/chapter-format.md`.

## Generate

### Initialize a Course

1. Reuse the subject, goal (`exam` / `understanding` / `engineering` / `balanced`), prior knowledge, and language already provided. Ask only for missing information affecting scope. Match the learner's language by default and respect a stated time budget.
2. When prior knowledge is uncertain and prerequisites matter, offer the optional 3–5 question diagnostic in `refs/quiz-format.md`. Use actual learner responses; never fabricate answers to finish initialization.
3. Define Learning Outcomes using `refs/backwards-design.md`, then write the roadmap using `refs/syllabus-format.md` and `refs/kud-mapping.md`. Include concept budgets, prerequisites, Know/Understand/Do targets, practice placement, and the assessment alignment table. Check coverage before finalizing.
4. Create index, log, and progress using their format references. Index any diagnostic. A diagnostic can change the starting chapter but does not mark skipped chapters read or mastered.
5. Generate the starting chapter. Default to one chapter per action; an explicit batch request may override this after the roadmap is set.

### Generate a Chapter

1. Read `refs/chapter-format.md` and `refs/content-evidence.md`; consult the relevant example for presentation, not unquestionable factual authority.
2. Read the syllabus and previous chapter (if it exists), plus actual prerequisites.
3. Write to the concept budget. Use a concrete problem, worked examples, explanations, misconceptions, short retrieval checks, and useful links. Adapt depth to the learner and task; no line-count quota.
4. Check facts, calculations, and runnable examples per `refs/content-evidence.md`. Distinguish executed from expected results. Check concept ordering and whether each target can be practiced.
5. Update index/log, then lint the course. Correct errors introduced by this action; identify unrelated existing errors separately.
6. Give a short cue for any scheduled lab, project, or review. Do not imply the learner completed the chapter.

### Generate a Quiz

1. Read the chapter, KUD mapping, and `refs/quiz-format.md`. For a re-quiz, also read weak concepts and the previous assessment.
2. Write five questions with an answer key and grading criteria, covering at least one Know, Understand, and Do target. Non-code subjects use subject-appropriate tasks without mandatory code questions.
3. Save an untaken assessment under `refs/index-format.md` naming rules. Answers in a local file are visible to anyone opening it; invite the learner to answer in chat before reading the key.
4. Update index/log and lint. Never overwrite a taken attempt; create a re-quiz.

### Generate Labs and Projects

1. Read target chapters, progress, practice schedule, and `refs/lab-format.md` or `refs/project-format.md`.
2. Select difficulty using `refs/assignment-quality.md`. Check the project prerequisites and short-course exception in `refs/project-format.md`. If evidence is missing, identify it and offer preparatory practice.
3. Run the applicable assignment quality gate. README, editable paths, scaffold, checks, and commands must agree. For code work, execute scaffold checks and confirm they fail for the intended unfinished learning target, not setup errors. An unrun package is not runtime-validated.
4. Provide verifiable acceptance criteria for open tasks and rubrics for non-code work. Generate separate solutions only when requested.
5. Update index/log and lint.

## Clarify and Walk Through

Assume a question means the current explanation has not landed. Stay with the exact confusion: expose the missing step, use a small example or counterexample, and invite a short check when useful. No fixed response length. If frustrated, acknowledge the difficulty briefly, then help. Do not infer mastery from “I explained it”; the learner may demonstrate understanding, say they understand, or choose to move on.

Start from the chapter for continuity, but consult reliable sources when it is incomplete, disputed, or wrong. Correct the immediate explanation before a file revision if necessary. Offer a focused revision for a durable gap; a requested revision authorizes related index/log maintenance. Follow `refs/chapter-revision.md` for scope and dependent assessments.

For a companion walkthrough:
1. Use a useful section-sized chunk. The learner may read it or ask you to explain it directly.
2. Ask one or two retrieval/prediction questions; recommend closing the section but record open-book or assisted work honestly.
3. Give targeted feedback per `refs/feedback-levels.md`. Teach a missing step, then offer a fresh check.
4. Let the learner skip, linger, or stop. Offer a quiz or light closing check when useful.

Pure clarification does not modify course files. A requested review authorizes recording its assessment; walkthrough observations are recorded only when requested. Moving on or receiving help is not independent mastery evidence.

## Review and Record

### Run a Quiz or Re-Quiz

1. Read the assessment and progress. Generate an untaken assessment if needed; never silently overwrite a completed quiz.
2. Present one question at a time. Ask for the answer and optional confidence **together**, after showing the question. Accept an answer without a rating and record “not provided”.
3. Save each answer, confidence, and hint/open-book context before the next question. An interrupted attempt remains in progress; resume at its first unanswered question instead of counting blanks as wrong.
4. After all answers, or explicit submission of the attempt, grade against the key. Explain errors and reasoning repairs. Delay feedback that would reveal a later answer. An explicitly skipped submitted question is incorrect; an unasked question is not a submission.
5. Record score and calibration per `refs/quiz-format.md`. Thin/missing confidence evidence is insufficient, not a psychological diagnosis.
6. Update progress and dates per `refs/spaced-repetition.md`, append the assessment event per `refs/index-format.md`, update the index score, then lint. Preserve verbatim answers and distinguish initial, re-quiz, diagnostic, and maintenance events.

### Other Reviews

- **Interleaved:** use `refs/interleaved-review.md`; mix recent chapters, record actual outcomes, keep it unscored. Record weak concepts only on request/agreement. It is not a passed chapter quiz.
- **Maintenance:** use `refs/spaced-repetition.md`; record pass/fail and evidence without inventing a five-question score. Update dates/log and lint.
- **Practice coaching:** help the learner reason and debug from the README; reveal full solutions only when requested. Review objective criteria and whether the assignment caused a failure. A requested review includes recording its result; pure coaching remains chat-only.

## Progress, Language, and Completion

- Match course language for headings, labels, explanations, and feedback. Keep identifiers and documented parser anchors fixed. Technical event metadata in HTML comments stays stable across languages. One foreign-language message is not a request to switch course language; switch on explicit preference and record it without rewriting history.
- `Read` means the learner reports finishing, asks to mark it read, or passes the chapter quiz. Offer a retrieval check without making it a prerequisite to recording reading. Keep weaknesses separate.
- Scores/dates need completed supporting records. A one-off full score is provisional; delayed independent retrieval and transfer support stronger mastery per `refs/spaced-repetition.md`.
- Follow `refs/progress-format.md` for completion. Diagnostic placement can leave skipped prerequisites unread; explain remaining requirements without forcing repetition merely to fill a dashboard. Content delivered, course completed, and lasting mastery are distinct claims.
- Before multi-step work, use a short checklist in an available planning tool or working note. `TodoWrite` is optional; its absence must not block work. Include references, evidence checks, writes, and validation. Mark steps done only after execution.
- Update relevant records before reporting a mutation complete. If a write/check fails, state what was saved and what remains. Reread shared files before writes and merge only intended entries so another conversation's progress is not overwritten.

## References

Read only the resources needed for the current work:

- `refs/content-evidence.md` — facts, sources, examples, evidence limits
- `refs/backwards-design.md` — outcomes and assessment alignment
- `refs/syllabus-format.md` — roadmap, prerequisites, budgets, practice placement
- `refs/kud-mapping.md` — factual, conceptual, practical targets
- `refs/chapter-format.md` — explanations and worked examples
- `refs/chapter-revision.md` — corrections and dependent content
- `refs/quiz-format.md` — questions, scoring, diagnostics, calibration
- `refs/spaced-repetition.md` — review policy, mastery evidence, maintenance
- `refs/feedback-levels.md` — task/process feedback
- `refs/interleaved-review.md` — unscored mixed practice
- `refs/lab-format.md`, `refs/project-format.md`, `refs/assignment-quality.md` — practice packages
- `refs/index-format.md`, `refs/progress-format.md` — durable records and parser fields
- `refs/examples/` — format examples; `course-zh-econ/` is the complete Chinese non-code fixture

`scripts/lint.py` checks required files, structure, identifiers, links, scores, and scheduling evidence. It does not prove factual accuracy or learning effectiveness. Run `bash {skill-dir}/scripts/tests/test_lint.sh` after changes to the checker or its formats.
