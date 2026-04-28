# Assignment Quality Contract

Labs and projects are practice packages. They must train the chapter's target mental moves, not just give the learner busywork. Use this contract when generating, validating, or reviewing any `labs/` or `projects/` artifact.

---

## 1. Core Rules

### Coherence Gate

`README.md` = scaffold = tests = runtime commands. All artifacts must describe the same assignment. If they disagree, the package is not publishable.

### Frame the Work, Leave the Skill

Pre-write everything that is not the learning target: imports, harness, file layout, helper functions, sample data, configuration, and boilerplate. TODOs mark exactly and only the core skill to practice.

One TODO = one coherent, testable behavior.

### No Hidden Prerequisites

The assignment may depend only on chapters listed in its `Chapters:` metadata. If a small prerequisite gap is unavoidable, include a short bridge note or worked mini-example. If the gap is large, do not generate the assignment; revise the syllabus or schedule it later.

### Difficulty Serves Learning

Good difficulty forces the target mental move and reveals a core mechanism. Bad difficulty comes from setup friction, vague wording, hidden prerequisites, brittle file paths, or too many unrelated moving parts.

### Tests Verify the Learning Objective

Tests must cover the lesson concept, include success and failure cases, expose common misconceptions, and fail for the initial scaffold. Tests verify understanding, not just API shape.

---

## 2. Package Layout

Use this structure for code-heavy labs and projects unless the subject is non-programming.

```text
labs/lab-01-topic/                  projects/proj-01-topic/
├── README.md                       ├── README.md
├── starter/                        ├── starter/
│   ├── src/                        │   ├── src/
│   ├── tests/                      │   ├── tests/
│   ├── provided/                   │   ├── provided/
│   ├── run.sh                      │   ├── run.sh
│   └── test.sh                     │   └── test.sh
├── reviews/                        ├── milestones.md (optional)
└── solution/                       ├── reviews/
                                    └── solution/
```

- `starter/src/` is editable by default.
- `starter/tests/`, `starter/provided/`, `starter/run.sh`, and `starter/test.sh` are frozen by default.
- `solution/` is generated only on request.
- `reviews/` is used only when reviewing submitted work.

Every assignment README should declare:

```markdown
> Editable paths: `starter/src/`
> Frozen paths: `starter/tests/`, `starter/provided/`, `starter/run.sh`, `starter/test.sh`
> Check command: `cd starter && ./test.sh`
```

For non-code subjects, replace `src/`, `tests/`, and scripts with equivalent artifacts: worksheets, answer templates, datasets, rubrics, or checklists.

---

## 3. TODO Design

### Rules

- Each TODO is precise, scoped, testable, and aligned to a chapter concept.
- One TODO should not hide multiple major tasks.
- For projects, TODOs map cleanly to milestones.
- TODOs should train the target mental move, not typing or boilerplate.

### Format

Use the language's native comment syntax:

```text
TODO: <one-sentence target behavior>
Why: <which concept this practices>
Hint: <minimal direction, not the answer>
Constraint: <boundary that must not be violated>
```

Good:

```python
# TODO: Implement round-robin scheduling for the ready queue.
# Why: This practices modeling state transitions across repeated steps.
# Hint: Use a deque; pop from the left and append unfinished tasks to the right.
# Constraint: Must handle an empty queue without crashing.
```

Bad:

```python
# TODO: 补全调度逻辑
```

Why bad: vague scope, no concept target, no hint, no testable boundary.

### Placeholders

Placeholders must fail clearly, not pass silently. Use `todo!()`, `unimplemented!()`, `pass`, `return []`, or sentinel values with explicit placeholder comments. Never use realistic-looking-but-wrong implementations.

---

## 4. Publishability Gate

Run this gate before releasing a lab or project to the learner.

| # | Check | What to verify |
|---|---|---|
| 1 | Prerequisites | Depends only on referenced chapters; bridge note exists for small gaps |
| 2 | Objective alignment | Every TODO maps to a learning objective; every test maps to a target capability |
| 3 | Artifact consistency | README, scaffold, tests, and runtime commands describe the same assignment |
| 4 | Runtime | `run.sh` / `test.sh` execute; paths and imports resolve |
| 5 | Difficulty calibration | Workload matches level; hints help without revealing the solution |
| 6 | Goal fit | Practice style matches exam / understanding / engineering / balanced goal |
| 7 | Review value | Reviewing the work will teach more than pass/fail |

Decision:
- Any failed check → repair before release.
- Multiple failures or wrong premise → redesign.
- Release only when all checks pass.

---

## 5. Test Quality

Tests verify target ability, not just API shape.

| Do | Don't |
|---|---|
| Cover the lesson objective | Require undocumented behavior |
| Include success and failure cases | Reward brittle hardcoding |
| Expose common misconceptions | Check only formatting or names unless that is the lesson |
| Fail for the initial scaffold | Pass silently on placeholder code |
| Use behavior-focused names | Use generic names like `test_1` |

For every learner-implemented function, document:

```text
Purpose: <one sentence>
Input: <param> — <what it represents>
Output: <what the return value means>
Key concept: <which chapter concept this exercises>
```

Test names should describe behavior: `test_moved_value_cannot_be_reused`, not `test_ownership_1`.

---

## 6. Bridge Support

When practice is blocked by a small prerequisite gap, provide one of:
- mini prerequisite note
- targeted worked example
- partial scaffold for non-goal portions
- focused pre-lab drill

The bridge must be smaller than the assignment and must not turn the assignment into a different lesson. Large gap → schedule the assignment later.

---

## 7. Review Protocol

When reviewing learner work, check in order:

1. Were editable TODOs completed?
2. Were frozen files preserved?
3. Did `run.sh` / `test.sh` work from the package root?
4. Did the implementation satisfy the real learning objective?
5. Is the learner demonstrating the target skill, or merely passing tests?
6. Was the assignment calibrated appropriately?

### Distinguish failure sources

| Signal | Attribution |
|---|---|
| Learner misunderstood the concept | Learner failure → remediate from the chapter |
| Learner got lost in setup or unclear wording | Assignment failure → repair package |
| Tests too easy | Assignment failure → strengthen tests |
| Tests require untaught material | Assignment failure → fix prerequisites or move assignment later |

Never collapse these into generic "needs work." If the assignment caused the struggle, record it as an assignment-quality failure, not a learner failure.

### Review output

When requested to record a review, write a concise note in `reviews/` or update `progress.md`:

```markdown
# Review: Lab 01 — Name Registry
- Date: YYYY-MM-DD
- Result: pass | partial | needs-revision
- Evidence: what the learner's work shows
- Concept strengths: ...
- Concepts to review: ...
- Assignment issues, if any: ...
- Next step: ...
```
