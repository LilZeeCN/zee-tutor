# Feedback Levels

Multi-level feedback model based on Hattie & Timperley (2007), applied during quiz review and clarification conversations.

## Evidence Foundation

- **Hattie & Timperley (2007)** — Feedback is among the most powerful influences on achievement (d = 0.73), but its effectiveness depends entirely on the level at which it operates. They identify four levels: task, process, self-regulation, and self. Task and process levels are the most effective for learning.
- **Hattie (2009)** — The most effective feedback answers three questions: Where am I going? How am I going? Where to next? Effective feedback moves the learner forward, not just judges the current state.

## The Four Levels

### 1. Task Level (always)

**What:** Is the answer correct or incorrect? What specifically is right or wrong about it?

**When to apply:** Every quiz question, every clarification answer.

**Example templates:**
- "Your answer to Q3 is incorrect. The key issue is {specific misconception}."
- "You correctly identified {part}, but missed {specific gap}."
- "✅ Correct. The key was {what made it work}."

**Rule:** Task-level feedback must be **specific** — name the exact concept, line of code, or reasoning step, not just "right" or "wrong."

### 2. Process Level (when answer is partial or incorrect)

**What:** What strategy did the learner use? Is there a better strategy for this type of problem?

**When to apply:**
- Any quiz question scored ⚠️ partial or ❌ incorrect.
- Any clarification where the learner's question reveals a flawed reasoning strategy.
- When the learner asks "how should I approach this?"

**Example templates:**
- "For Q3, you applied {strategy}, but the more effective approach here is {alternative strategy} because {reason}. See Chapter NN, Section '{section}'."
- "The pattern you used works for {case A}, but this is {case B}. The distinguishing feature is {key difference}."
- "Your debugging approach was to {X}. A more systematic approach: {step-by-step strategy}. This works better because {reason}."

**Rule:** Process-level feedback must reference the **specific chapter section** where the correct strategy is taught. Do not teach new content in feedback — point back to the wiki.

### 3. Self-Regulation Level (when confidence is miscalibrated)

**What:** How did the learner monitor their own understanding? Did they predict their performance accurately?

**When to apply:**
- Confidence calibration reveals a mismatch (rated High but scored incorrect, or rated Low but scored correct).
- During re-quizzes (second attempt or later).
- When the learner asks "why did I get this wrong?" or "I thought I understood this."
- During interleaved review discussions.

**Example templates:**
- "You rated your confidence on Q3 as High, but scored incorrect. This suggests '{concept}' feels more familiar than it actually is — a common illusion of competence (Bjork et al., 2013). Consider reviewing Chapter NN Section '{section}' before re-attempting."
- "You were unsure about Q5 but got it right. You may understand {concept} better than you realize. To confirm, try explaining it in your own words."
- "Across this quiz, you consistently overestimated your grasp of {topic}. This pattern suggests reviewing the material actively (self-testing, not re-reading) before the next quiz."

**Rule:** Self-regulation feedback must connect the miscalibration to a **concrete study strategy adjustment**, not just note that it happened.

### 4. Self Level (only when learner is frustrated)

**What:** Acknowledgment, encouragement, emotional support.

**When to apply:**
- When the learner sounds frustrated or discouraged (per SKILL.md Rule 6: "If the learner sounds frustrated or stuck, acknowledge it before explaining").
- **Never** as the primary feedback for quiz questions. Self-level feedback alone is the least effective level (Hattie & Timperley, 2007).

**Example templates:**
- "This is a genuinely tricky concept — most learners stumble here. Let's break it down."
- "I can see you've been working hard on this. The confusion you're hitting is actually a sign you're engaging deeply."

**Rule:** Self-level feedback is a **preamble**, not a substitute. Always follow with task-level or process-level feedback.

## How Levels Combine

For a single piece of feedback, apply levels in this priority order:

| Situation | Levels to apply |
|---|---|
| Correct answer | Task only |
| Correct answer, but learner predicted Low | Task + Self-regulation |
| Partial answer | Task + Process |
| Incorrect answer | Task + Process |
| Incorrect answer + overconfidence | Task + Process + Self-regulation |
| Frustrated learner | Self (preamble) + Task + Process |

## Integration with Zee-tutor Modes

### REVIEW Mode (quiz feedback)

In quiz file format, the `**Note:**` field delivers task-level feedback. The new `**Process note:**` field delivers process-level feedback. The confidence calibration report (see `refs/quiz-enhancement.md`) delivers self-regulation feedback.

### CLARIFY Mode (conversation feedback)

- **Default:** Task-level (answer the specific question).
- **When the learner's question reveals a flawed strategy:** Add process-level feedback (identify the strategy issue, point to the relevant chapter section).
- **When the learner asks "why did I get this wrong?":** Add self-regulation feedback (help them see the gap between their predicted and actual understanding).
- **When the learner is frustrated:** Start with self-level (acknowledge), then task + process.

### GENERATE Mode

Feedback levels do not apply during content generation. This model is for REVIEW and CLARIFY modes only.
