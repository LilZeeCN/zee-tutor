# Lab Format Specification

Labs are hands-on projects stored in `labs/lab-{number}-{topic}/`. They turn chapter knowledge into practical skill.

## Directory Structure
```
labs/lab-01-topic/
├── README.md          ← instructions (the main file)
├── starter/           ← starter code (if any)
│   ├── src/           ← editable learner code
│   ├── tests/         ← frozen checks when applicable
│   ├── provided/      ← frozen helpers/data when applicable
│   ├── run.sh         ← run command for code-heavy labs
│   └── test.sh        ← check command for code-heavy labs
├── reviews/           ← review notes, generated only when requested
└── solution/          ← reference solution (generated on request)
    └── ...
```

## README.md Structure

```markdown
# Lab {N}: {Title}
> Chapters: [[chapters/03-topic]], [[chapters/04-topic]]
> Difficulty: beginner | intermediate | advanced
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
When done, tell the tutor. Your code will be reviewed and the result logged to progress.md.
```

## Design Rules
1. Each lab exercises 1-3 chapters, not more.
2. Requirements must be specific enough to verify programmatically or by inspection.
3. The starter code should compile/run but be incomplete — the learner fills in the gaps.
4. Difficulty should match the chapters it covers, not jump ahead.
5. Apply `refs/assignment-quality.md` before release.
6. For code-heavy labs, include tests or checks that fail for the initial scaffold and pass when the target skill is implemented.
7. TODOs must be precise, concept-aligned, and solution-preserving: tell the learner what behavior to implement and why, but not the full answer.
8. If the lab is non-code, replace tests/scripts with an explicit rubric or checklist that verifies the target mental move.
