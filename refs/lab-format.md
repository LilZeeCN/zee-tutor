# Lab Format Specification

Labs are hands-on exercises stored in `labs/lab-{number}-{topic}/`. They turn chapter knowledge into practical skill.

## Directory Structure

Use the tier-specific layout in `refs/assignment-quality.md`. `README.md` declares editable and frozen paths. Structured work must include an editable path for learner-written tests; open work leaves implementation and tests to the learner.

## README.md Structure

```markdown
# Lab {N}: {Title}
> Chapters: [[chapters/03-topic]], [[chapters/04-topic]]
> Difficulty: guided | structured | open
> Estimated time: 30-60 min
> Editable paths: `starter/src/`
> Frozen paths: `starter/tests/`, `starter/provided/`, `starter/run.sh`, `starter/test.sh`
> Check command: `cd starter && ./test.sh`

## Objective
One paragraph. What the learner will build and what concept it exercises.

## Requirements
Numbered list of specific, testable requirements.
1. The program must accept X as input
2. It must handle edge case Y
3. Output must match format Z

## Hints
Expandable hints — progressive, not giving away the answer.
<details><summary>Hint 1: Where to start</summary>
Start by defining the struct for...
</details>

<details><summary>Hint 2: Handling the tricky part</summary>
Remember from [[chapters/03-topic]] that...
</details>

## Stretch Goals
Optional extensions for learners who finish early.

## Completion
When done, request a review. That request includes recording the result in progress and the activity log; ordinary coaching remains chat-only.
```

## Design Rules
1. Each lab exercises 1-2 chapters, not more. (3+ chapters is project territory.)
2. Requirements must be specific enough to verify programmatically or by inspection.
3. Guided/structured starter code compiles/runs but fails the target checks until completed. Open labs provide acceptance criteria instead of a scaffold.
4. Content must not jump ahead of the chapters it covers.
5. Before generating, read `progress.md` and pick the difficulty tier per the Difficulty Tiers section of `refs/assignment-quality.md`.
6. Apply `refs/assignment-quality.md` (layout, TODO design, tests, publishability gate) before release.

## Non-Code Adaptation

For subjects that are not programming (e.g. history, philosophy, biology, math proofs), replace the code-centric directory structure with equivalent artifacts:

```
labs/lab-01-topic/
├── README.md              ← instructions with rubric
├── starter/
│   ├── worksheet.md       ← editable: prompts, questions, or blanks to fill
│   ├── provided/          ← frozen: source texts, datasets, reference tables
│   └── rubric.md          ← frozen: how the work will be evaluated
├── reviews/               ← review notes (on request)
└── solution/              ← model answers (on request)
```

### README.md for non-code labs

```markdown
# Lab {N}: {Title}
> Chapters: [[chapters/02-topic]]
> Difficulty: guided | structured | open
> Estimated time: 30-60 min
> Editable paths: `starter/worksheet.md`
> Frozen paths: `starter/provided/`, `starter/rubric.md`
> Check command: self-check against `starter/rubric.md`

## Objective
What mental move this lab practices (e.g. "construct a valid argument using modus ponens").

## Instructions
Step-by-step prompts or questions. Each must map to a chapter concept.

## Submission
Complete `starter/worksheet.md` and tell the tutor. Your work will be reviewed against `starter/rubric.md`.
```

### Rubric format

```markdown
# Rubric: Lab {N} — {Title}

| Criterion | Target | Evidence |
|-----------|--------|----------|
| {e.g. "Correctly identifies premises and conclusions"} | {e.g. "All 3 arguments analyzed correctly"} | {how the tutor checks} |
| {e.g. "Constructs valid counterexample"} | {e.g. "At least 1 valid counterexample"} | {how the tutor checks} |

Pass: all criteria met. Partial: most criteria met. Needs revision: ≥1 criterion fully missing.
```
