# Chapter Format Specification

Every chapter is a self-contained teaching document. A reader learns from THIS file — not from conversation with AI.

The core teaching method is **thinking process externalization**: show the reader how an experienced person reasons through problems, not just the final answer. Every chapter follows the flow: **scene/problem → attempt (possibly failing code) → why it fails → correct approach → extract rule.**

## Required Sections (in order)

### 1. Front Matter
```
# {Chapter Number}. {Title}
> Prerequisites: [[01-topic]], [[03-topic]]
> Estimated time: 30 min
```

### 2. Opening Hook (3-6 sentences)

Start with a concrete, realistic problem — ideally one that produces a real bug or a compile error. Show code that breaks, not a toy example. The reader should feel "oh, I've seen this kind of bug" or "wait, why doesn't this work?" Never open with a definition.

### 3. Core Content

Teaching order within each H2 section:
1. **Scene** — what we're trying to do (a concrete task, not an abstract goal).
2. **Attempt** — write the code a beginner would try. Let it fail.
3. **Why it fails** — explain the underlying model that makes the failure inevitable.
4. **Correct approach** — show the right code.
5. **Extract rule** — generalize into a reusable thinking pattern.

Mandatory elements:

- **Thinking process blocks.** Before every core code example, include a paragraph starting with `**Thinking:**` that shows the reasoning chain: what problem we face → how we think through it → what we decide to write. The reader should learn HOW to think, not just WHAT to type. Thinking text should be at least half the length of the code it precedes.

- **Line-by-line explanation.** For 1-2 key code blocks per chapter, add a numbered explanation list (①②③) after the code. Each item: what the line does, why it's written that way, what breaks without it. This is NOT inline comments — it's expanded teaching after the block.

- **Contrast arguments ("Why this, not that?").** At least 2 per chapter. Present the alternative approach, explain its flaw, then explain why the chosen approach is better. Use `**Why not X?**` or `**Why this instead of X?**` as headers or bold labels.

- **Pattern extraction.** At least 1 per chapter. After a concrete example, extract a reusable thinking rule. Format: `> **Pattern:** ...` in a blockquote. These are the nuggets the reader remembers after they forget the details.

- One concept per H2 section. Do not bundle two ideas under one heading.
- **Examples before definitions.** Show the thing, then name it.
- Use progressive complexity: simplest case → edge case → full picture.
- Code examples must be runnable as-is (no `...` elisions in executable blocks).

- Use `> 🤔 Think Stop` blockquotes to embed Socratic pauses. These must be **directive** — guide a specific reasoning chain, don't ask open-ended "what do you think?" questions.
  ```
  > 🤔 **Think Stop:** `let x = 5; let y = x;` compiles fine — both x and y are usable.
  > But `let s1 = String::from("hi"); let s2 = s1;` kills s1. Same syntax, different behavior.
  > Before reading on — what's different about these two types that would justify different rules?
  ```
  Place 2-4 think stops per chapter. One after the opening problem, one mid-chapter, one before the key insight.

### 4. Common Mistakes and Coding Traps

Two parts:

**Conceptual misconceptions** (3-5 bullets):
```
❌ **Mistake:** "References and pointers are the same thing."
✅ **Reality:** References are always valid; pointers can be null or dangling.
```

**Coding traps** (use a table when 3+):
```
| Trap | Symptom | Fix |
|------|---------|-----|
| Using `==` to compare strings | Always returns false or wrong result | Use `.equals()` or `eq()` |
```

These are not theoretical — they are actual code mistakes with observable symptoms.

### 5. Pattern Summary

Not just knowledge points — extract the **thinking methods** the reader should internalize. What mental model should they use when facing similar problems? Format as a short numbered list or blockquoted rules.

### 6. Key Takeaways
Numbered list of 3-6 core ideas. Each one sentence. A learner who remembers only this list should still have the essential knowledge.

### 7. Cross-Links
```
## What's Next
- Ready for: [[05-next-topic]] — builds directly on {concept}
- Related: [[03-related-topic]] — covers {connection}
- Deep dive: [[12-advanced-topic]] — for when you want the full picture
```

## Style Rules
- Write for a smart adult, not a child. Respect the reader's intelligence.
- Conversational but precise. "This might surprise you" is fine; "Let's explore together!" is not.
- Prefer concrete over abstract. If you can show it in code or a diagram, do that instead of explaining in prose.
- Chapter length: **500-900 lines** for substantial topics. Below 300 is always too shallow unless the topic is intentionally small. Over 900 means consider splitting, unless the chapter's concept budget genuinely requires a long, textbook-style treatment.
- Use `**bold**` for terms being defined for the first time. Use `*italics*` for emphasis.
- Every code block has a language tag.
- Think Stops ask the reader to reason about a specific scenario, not vague reflection. Bad: "Why do you think this matters?" Good: "If both s1 and s2 point to the same heap data, what happens when both go out of scope?"

## Goal-Type Adaptation

Adapt chapter content based on the course goal (set during initialization in `progress.md`):

### `exam` — Exam Preparation
- Lead every major section with a **definition block** in bold, then expand.
- Include a **"What gets tested"** note after each concept: common exam formats (multiple choice, short answer, trace-the-output) and typical trick questions.
- Add **edge case tables**: enumerate boundary conditions the exam is likely to probe.
- Code examples should be short and traceable — the reader should be able to run them mentally.
- Common Mistakes section is critical: map each mistake to a specific exam trap.

### `understanding` — Deep Understanding
- Lead with **analogies and mental models** before formal definitions.
- Include extended **"Why is it designed this way?"** contrast arguments — not just what, but the historical or engineering motivation.
- Think Stops should be open-ended but guided: "Before reading on, write down your prediction for what happens. Then check."
- Code examples can be longer and more exploratory — show the reader the full reasoning journey.
- Pattern Summary is the most important section — prioritize extracting transferable mental models.

### `engineering` — Practical Engineering
- Lead with **real-world use cases**: "Here's the production scenario where you'll use this."
- Code examples should be **idiomatic, production-style** — not minimal toy snippets. Include error handling, naming conventions, and realistic data.
- Add a **"When to use / When not to use"** decision table for each major concept.
- Contrast arguments should compare against real alternative approaches the reader would actually encounter.
- Common Mistakes should focus on **runtime bugs and performance traps**, not just compiler errors.

### `balanced` — Mixed
- Alternate between exam-style precision and understanding-style depth across sections.
- Include at least one section of each type: definition-focused, analogy-focused, and practice-focused.
- Use the default chapter structure without strong bias in any direction.
