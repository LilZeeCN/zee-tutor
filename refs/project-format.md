# Project Format Specification

Projects are integrative, multi-chapter assignments stored in `projects/proj-{number}-{topic}/`. They are larger than labs — closer to real-world tasks with architecture decisions, multiple files, and iterative milestones.

## When to Create a Project

For a normal course, use projects after the learner has demonstrated the required concepts from at least three target chapters, usually after chapter 4. Evidence may be passing quizzes (≥3/5) or reviewed equivalent work; reading alone is insufficient.

Short courses: default to labs for fewer than five chapters. If the learner explicitly requests a project, allow a proportionate capstone integrating the available targets after checking those prerequisites; do not impose a contradictory four-chapter minimum. A task practicing one isolated concept remains a lab.

## Directory Structure

Use the tier-specific layout in `refs/assignment-quality.md`. Milestones live in `README.md`. Structured scaffolds compile; open projects provide requirements and acceptance criteria without imposing a hidden reference architecture.

## README.md Structure

```markdown
# Project {N}: {Title}
> Chapters: [[chapters/03-topic]], [[chapters/04-topic]], [[chapters/06-topic]], ...
> Difficulty: structured | open
> Estimated time: 2-6 hours
> Editable paths: `starter/src/`
> Frozen paths: `starter/tests/`, `starter/provided/`, `starter/run.sh`, `starter/test.sh`
> Check command: `cd starter && ./test.sh`

## Overview
2-3 paragraphs. What the learner will build, why it matters, and what real-world scenario it simulates.

## Architecture
For structured projects, describe the necessary interfaces and module skeleton. For open projects, state external constraints and ask the learner to propose the architecture; do not pre-solve the design. Include a diagram only when it clarifies a given constraint.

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
Ask for a review at each milestone. A requested review includes recording its result and milestone progress; ordinary coaching does not update records.
```

## Design Rules
1. Normally synthesize at least three chapters; apply the explicit short-course capstone exception above.
2. Milestones must be sequential — each builds on the previous. No parallel tracks.
3. A structured scaffold must compile/run and its checks must expose the unfinished target. Open projects need objective acceptance criteria, not a pre-written scaffold.
4. Include real-world motivation — "you're building X because Y is a common problem."
5. Design Decisions section is mandatory. Projects teach architecture thinking, not just coding.
6. Before generating, read `progress.md` and pick the difficulty tier (`structured` or `open`) per the Difficulty Tiers section of `refs/assignment-quality.md` — scaffold fading and the feedback loop decide, not intuition.
7. Apply `refs/assignment-quality.md` (layout, TODO design, tests, publishability gate) before release. Every milestone must map to chapter concepts and to tests/checks or a clear manual review rubric.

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

### README.md for non-code projects

Use the same README structure as code projects, with this metadata block:

```markdown
# Project {N}: {Title}
> Chapters: [[chapters/03-topic]], [[chapters/04-topic]], [[chapters/05-topic]]
> Difficulty: structured | open
> Estimated time: 2-6 hours
> Editable paths: `starter/notes.md`
> Frozen paths: `starter/provided/`, `starter/rubric.md`
> Check command: milestone review against `starter/rubric.md`
```

Each milestone section names its deliverable and the rubric criteria it is evaluated against.
