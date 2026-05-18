# Project Format Specification

Projects are integrative, multi-chapter assignments stored in `projects/proj-{number}-{topic}/`. They are larger than labs — closer to real-world tasks with architecture decisions, multiple files, and iterative milestones.

## When to Create a Project

Only after the learner has completed at least 4-5 chapters with passing quiz scores. Projects should synthesize knowledge, not introduce it.

## Directory Structure
```
projects/proj-01-topic/
├── README.md              ← full project brief + milestones
├── starter/               ← scaffolding code (compiles, mostly empty)
│   ├── src/
│   │   ├── main.rs
│   │   └── lib.rs
│   ├── tests/
│   ├── provided/
│   ├── run.sh
│   ├── test.sh
│   └── Cargo.toml
├── reviews/               ← review notes, generated only when requested
└── solution/              ← reference solution (generated on request only)
    └── ...
```

## README.md Structure

```markdown
# Project {N}: {Title}
> Chapters: [[chapters/03-topic]], [[chapters/04-topic]], [[chapters/06-topic]], ...
> Difficulty: intermediate | advanced
> Estimated time: 2-6 hours
> Editable paths: `starter/src/`
> Frozen paths: `starter/tests/`, `starter/provided/`, `starter/run.sh`, `starter/test.sh`
> Check command: `cd starter && ./test.sh`

## Overview
2-3 paragraphs. What the learner will build, why it matters, and what real-world scenario it simulates.

## Architecture
Describe the high-level design the learner should aim for — modules, data flow, key interfaces. Include a simple diagram if helpful (ASCII or mermaid).

## Milestones
Break the project into 3-5 sequential milestones. Each milestone produces something runnable or testable.

### Milestone 1: {name}
**Goal:** One sentence.
**Requirements:**
1. ...
2. ...
**Checkpoint:** How the learner knows this milestone is done (e.g. "run `cargo test m1` and see 3 green").

### Milestone 2: {name}
...

## Design Decisions
List 2-3 open design questions the learner must think through. Don't give the answer.
- "Should X use a HashMap or a Vec? Consider the access patterns from Ch 05."
- "How will you handle errors here? Review [[chapters/07-error-handling]]."

## Stretch Goals
Optional extensions that push beyond the course scope.

## Submission
When done, tell the tutor. The project will be reviewed milestone by milestone and logged to progress.md.
```

## Design Rules
1. Projects span at least 3 chapters. If it only needs 1-2, it's a lab, not a project.
2. Milestones must be sequential — each builds on the previous. No parallel tracks.
3. The starter scaffold must compile/run out of the box (even if it does nothing useful yet).
4. Include real-world motivation — "you're building X because Y is a common problem."
5. Design Decisions section is mandatory. Projects teach architecture thinking, not just coding.
6. Difficulty should be one step above the hardest lab the learner has completed.
7. Apply `refs/assignment-quality.md` before release.
8. Every milestone must map to chapter concepts, TODOs, and tests/checks or a clear manual review rubric.
9. Tests/checks should fail for the initial scaffold and become progressively passable as milestones are completed.
10. Pre-fill setup and boilerplate that are not the target skill; difficulty should come from design judgment and concept application, not environment friction.

## Non-Code Adaptation

For non-programming subjects, replace the code scaffold with research or analysis artifacts:

```
projects/proj-01-topic/
├── README.md              ← project brief + milestones
├── starter/
│   ├── notes.md           ← editable: the learner's working document
│   ├── provided/          ← frozen: source materials, datasets, templates
│   └── rubric.md          ← frozen: milestone-level evaluation criteria
├── reviews/
└── solution/              ← model answer (on request)
```

Each milestone in a non-code project produces a deliverable (an essay section, an analysis, a documented argument) evaluated against `rubric.md`. The milestone checkpoint is a tutor review, not a test script.
