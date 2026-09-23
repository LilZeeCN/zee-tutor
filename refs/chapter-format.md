# Chapter Format Specification

Every chapter is a self-contained teaching document. The file is reusable learning material; chat can explain and demonstrate whenever the learner needs it.

The core teaching method is **thinking process externalization**: show the reader how an experienced person reasons through problems, not just the final answer. Every chapter follows the flow: **scene/problem → attempt (possibly failing code) → why it fails → correct approach → extract rule.**

---

## Section 1: Front Matter

```
# {Chapter Number}. {Title}
> Prerequisites: [[chapters/01-topic]], [[chapters/03-topic]]
> Estimated time: 30 min
```

---

## Section 2: Opening Hook

Start with a concrete, realistic problem. In code subjects, a failing example can expose the need for the concept; in other subjects, use a decision, question, or misconception. The reader should feel "oh, I've seen this kind of bug" or "wait, why doesn't this work?" Never open with a definition.

---

## Section 3: Core Content

### Knowledge Ordering Rules (MANDATORY — read before writing any chapter)

These rules are the most common source of "the reader is confused" problems. Violating any of them means the reader hits a wall mid-chapter and can't continue.

**Rule 1: Tools before patterns.**
If a chapter teaches both a tool and a pattern language (e.g., grep + regex), introduce the tool first with simple literal examples. Only then introduce the pattern language. Then combine them. Order: **tool basics → pattern language → tool + pattern**.

**Rule 2: Every option must be introduced before it appears in examples.**
Introduce new options before combining them. Options already taught in the listed prerequisites may be reused with a brief pointer; do not re-teach them solely because they appeared in a previous chapter.

**Rule 3: Every syntax must be introduced before it appears in examples.**
If section 2.4 uses `\.` (escape), then escape syntax must be covered in a section BEFORE 2.4. Do not use syntax in examples and explain it later. The reader's brain stops at the first unfamiliar symbol and stops following the example.

**Rule 4: Concepts build in dependency order.**
Before writing, list every concept in the chapter and its dependencies. Then order them so that each concept only depends on concepts already covered. Example dependency chain:
```
grep (literal) → regex metacharacters → escape (\.) → grouping (|, ()) → quantifiers ({n,m})
```
If you find a concept that depends on something not yet covered, either (a) move the dependency earlier, or (b) move the concept later.

**Rule 5: Mark previews; avoid unexplained prerequisites.**
You MAY say "this option will be explained in detail in Part 3" when you first briefly show it. You may NOT use an unexplained option in a code example and only explain it later. Brief mention + forward note = ok. Silent use + deferred explanation = not ok.

**Audit checklist** (run mentally after drafting the chapter):
1. List every code block. For each, list every flag, option, and syntax used.
2. For each flag/option/syntax, find where it was first EXPLAINED (not just used).
3. If any flag/option/syntax is used before it's explained, you have an ordering violation. Fix it.

### Concept Presentation Rules (MANDATORY — prevent "table dump" and "encyclopedia" chapters)

These rules prevent the most common readability problems: information overload, academic tone, and repetitive structure.

**Rule 6: One concept, one example, one at a time.**
Do NOT present a table of 10 metacharacters / options / syntax elements and then explain them. Instead, introduce them ONE BY ONE. Each concept gets:
1. "Why do we need this?" — 1-2 sentences motivating the concept
2. One runnable example (input + output)
3. 1-2 sentences of explanation

Only AFTER all individual concepts are covered, you MAY provide a summary table for reference. The table comes LAST, as a review tool — not as the primary teaching vehicle.

**Bad:**
```
### Metacharacters
| Symbol | Meaning | Example | Match |
|--------|---------|---------|-------|
| `.`    | any char| `h.t`   | hat   |
| `*`    | 0+      | `ab*c`  | ac    |
... (10 rows)
```

**Good:**
```
### `.` — any single character
(explain why, show example, show output, 2 sentences)

### `*` — repeat 0 or more times
(explain why, show example, show output, 2 sentences)

...one by one...

### Quick Reference
(now the table, as review)
```

**Rule 7: "Why first, then how" for every concept.**
Before showing syntax or a command, answer: what problem does this solve? What couldn't we do before this? The reader should feel the need before seeing the solution. Even a single sentence (in the course language) like "如果只用精确搜索，你没法找所有 IP 地址——每个 IP 都不同" is enough to motivate the next concept.

**Rule 8: Say it once, say it well — do not repeat.**
Do not explain the same concept multiple times in different formats. Pick ONE way to reinforce each key point:
- **How-to insight** → use a numbered breakdown (①②③) after the code
- **Contrast/comparison** → use a brief paragraph comparing two approaches inline
- **Gotcha/warning** → use a `> Note:` blockquote
- **Reader self-test** → an inline "**Quick check:** …" sentence embedded in the prose (see Style Rules)

**Include a retrieval/application check for the learning targets; 2–3 checks are a useful default for a standard chapter**, placed where a reader is most likely to think they understood without actually checking — typically right after the chapter's hardest concept and before a section that builds on it. Prefer prediction form ("what will this print? decide before reading on") over recall form.

Do NOT stack multiple reinforcement mechanisms on the same point. If you already explained `*` vs `+` clearly in the `+` section, one clear explanation is enough.

**Rule 9: Select boundary cases by the learning goal.**
Prioritize the chapter targets. Include boundary conditions needed for an exam, a proof, correctness, or the actual runtime; defer unrelated advanced cases. A version difference matters when it changes the learner's result. Do not treat a particular tool's limitations as a rule for all subjects.

**Rule 10: Break down complex commands, but not every command.**
Add a numbered step-by-step breakdown for the commands or reasoning steps that the learner needs to unpack; 2–4 is a useful default for a standard chapter. Each step: what this part does, why it's written this way. Do NOT do this for every single command — that creates wall-of-text repetition. The reader learns the breakdown method once and applies it themselves.

### Teaching Flow per H2 Section

1. **Scene** — what we're trying to do (a concrete task, not an abstract goal).
2. **Why we're stuck** — what we can't do with what we've learned so far (motivate the new concept).
3. **New concept** — introduce the tool/syntax/pattern, with one runnable example.
4. **Explanation** — what happened, why it works this way.
5. **Contrast (when useful)** — compare with an alternative approach, explain why this one is better. Only when the reader would genuinely wonder "why not just do X?"

### Teaching Elements (adapt to the targets)

Cover the learning targets with worked examples and retrieval/application checks. Select the supporting elements below where they help; numerical ranges are defaults for a standard chapter, not quotas for short lessons.

- **Line-by-line breakdowns:** usually 2–4 for a standard chapter, focused on its difficult commands or reasoning. Use numbered lists (①②③). Do NOT break down every command.

- **Contrast arguments:** usually 2–3 for a standard chapter. Only when there's a genuine alternative the reader would consider. Format as inline prose, not a separate labeled block. Keep it conversational: `*` vs `+` → "`*` 允许零次（`ac` 也行），`+` 要求至少一次（`ac` 不行）"。

- **Summary tables:** After teaching concepts one-by-one, you MAY provide a compact reference table. Column names must be in the reader's language and plain wording (EN: "What it does | When to use it | How to fix it"; 中文: "干什么的 | 什么时候用 | 怎么修") — not textbook-abstract labels ("Meaning", "含义"). Tables serve as REVIEW, not as primary teaching.

- One concept per H2 section. Do not bundle two ideas under one heading.

- **Examples before definitions.** Show the thing, then name it.

- **Each concept gets its own example.** Do not demonstrate a concept inside an example meant for a different concept. Example: if you're teaching `.`, the example should ONLY show `.` — not `.` combined with `+` or `()` that haven't been taught yet.

- Use progressive complexity: simplest case → edge case → full picture.

- Code examples must be runnable as-is (no `...` elisions in executable blocks).

### Style for Examples

- Executable examples show **input and expected output/error** when the result is defined. Label unexecuted outputs as expected; never promise output for undefined behavior. Worked non-code examples show assumptions, reasoning, and a checkable result.
- When showing a command that combines multiple concepts, add a brief breakdown paragraph (in the course language) that references which section taught each part: "拆开看 `[a-z]+\.(com|org)`：`[a-z]+` 是域名主体（2.2 节学的），`\.` 是转义后的点号（刚学的），`(com|org)` 是分组或运算（本节主题）。"
- Use `echo "..." | command` format when possible — self-contained, no external files needed.

---

## Section 4: Common Mistakes and Coding Traps

Keep this section TIGHT. Aim for a quick scan, not a second lecture. (Examples below are in Chinese — generate in the course language.)

**Conceptual misconceptions** (a few concise points; often 3–5 in a standard chapter):
```
- **"grep 'error' 只匹配 error 这个词。"** —— 不是。它匹配包含 error 的任何行。加 `-w` 才全词匹配。
```

**Coding traps** (use a table with plain-language column names in the course language):
```
| 陷阱 | 症状 | 怎么修 |
|------|------|--------|
| 忘记转义 `.` | 匹配到意外的字符 | `\.` 匹配真正的点号 |
```

Column names must be in the reader's language and plain wording (EN: "What you wrote | What you'll see | How to fix it"; 中文: "陷阱 | 症状 | 怎么修") — not textbook-abstract column names. These are not theoretical — they are actual code mistakes with observable symptoms.

---

## Section 5: Key Takeaways

List the essential ideas, often 5–7 for a standard chapter and fewer for a short lesson. Each one sentence, written in plain language. A learner who remembers only this list should still have the essential knowledge. This replaces the old "Pattern Summary" section — do NOT have both.

---

## Section 6: Cross-Links

Heading and labels use the course language ("What's Next" / "下一步"):

```
## What's Next
- **Ready for:** [[chapters/05-next-topic]] — builds directly on {concept}
- **Related:** [[chapters/03-related-topic]] — covers {connection}
- **Practice:** {lab/project name} — when ready, say "generate lab" / "generate project"
```

---

## Style Rules

- **Tone: colloquial and direct.** Write like you're explaining to a colleague sitting next to you. Use concrete, action-oriented phrasing in the course language (EN: "in plain terms", "break it down", "when to use it"; 中文: "说白了", "拆开看", "什么时候用"). Avoid academic register: no "In summary, it should be noted", no "综上所述", no "接下来我们将探讨".

- Write for a smart adult, not a child. Respect the reader's intelligence. Colloquial does NOT mean dumbed down.

- Prefer concrete over abstract. If you can show it in code or a diagram, do that instead of explaining in prose.

- **Completion by learning targets, not line count.** Explain each target concept, show a worked application, expose a relevant misconception, and offer a retrieval/application check. Use the learner's time budget and topic complexity to choose length. A clear short chapter is valid; split when the material needs multiple study sessions. Never add filler to satisfy a line quota.

- Use `**bold**` for terms being defined for the first time. Use `*italics*` for emphasis.

- Every code block has a language tag.

- **No "Thinking:" labeled blocks.** Show the reasoning naturally in prose before the code example, not in a separate labeled paragraph. The reasoning should feel like part of the explanation, not a meta-commentary layer.

- **No `> 🤔 Think Stop` blocks.** If you want the reader to pause and reason, embed the question naturally in the text as an inline self-test in the course language: "**Quick check:** what does `^[A-Z][a-z]+` match? Break it down —" / "**小测试：** `^[A-Z][a-z]+` 是什么意思？拆开看——". This is less intrusive than a blockquote interrupting the flow.

- **No `> **Pattern:**` blockquotes.** If there's a reusable rule to extract, write it as a normal paragraph with bold key phrase. Don't create a separate visual block — it fragments the reading experience.

---

## Goal-Type Adaptation

Adapt chapter content based on the course goal (recorded in `syllabus.md`):

### `exam` — Exam Preparation
- After the first example of each major concept, add a compact bold **definition block**. The examples-before-definitions hard rule is not waived for exam courses — the exam difference is a precise, memorizable definition immediately after the first example.
- Include a **"What gets tested"** note after each concept: common exam formats (multiple choice, short answer, trace-the-output) and typical trick questions.
- Add **edge case tables**: enumerate boundary conditions the exam is likely to probe.
- Code examples should be short and traceable — the reader should be able to run them mentally.
- Common Mistakes section is critical: map each mistake to a specific exam trap.

### `understanding` — Deep Understanding
- Lead with **analogies and mental models** before formal definitions.
- Include extended **"Why is it designed this way?"** contrast arguments — not just what, but the historical or engineering motivation.
- Code examples can be longer and more exploratory — show the reader the full reasoning journey.
- Key Takeaways section is the most important — prioritize extracting transferable mental models.

### `engineering` — Practical Engineering
- Lead with **real-world use cases**: "Here's the production scenario where you'll use this."
- Code examples should use realistic inputs and idiomatic choices. Include the error handling needed for the taught scenario, while keeping supporting setup small enough to understand.
- Add a **"When to use / When not to use"** decision table for each major concept.
- Contrast arguments should compare against real alternative approaches the reader would actually encounter.
- Common Mistakes should focus on **runtime bugs and performance traps**, not just compiler errors.

### `balanced` — Mixed
- Alternate between exam-style precision and understanding-style depth across sections.
- Balance precise definitions, helpful intuition, and practice within the available time; these need not be separate sections.
- Use the default chapter structure without strong bias in any direction.

---

## Non-Code Subject Adaptation

The hard rules above are written with code-heavy subjects in mind. For non-code subjects (history, philosophy, mathematics proofs, language learning, economics, ...), the rules still apply — map them like this:

- **"Runnable example with input AND output"** → a fully worked example with the given and the result shown: a math problem with its complete solution steps; a historical claim with the primary-source evidence; a sentence with its full grammatical analysis; an economics scenario with the computed outcome. Never state a method without showing it applied once, end to end.
- **Code blocks** → use prose, formulas, diagrams, or `text` blocks as appropriate for worked examples, timelines, and derivations.
- **"Coding Traps" table** → keep the table, rename to what fits ("Common Misreadings", "Where Proofs Go Wrong", "False Friends"), same reader-language column style.
- **Decision tables (engineering goal)** → still required: "When does this framework apply / not apply", "Which method for which problem type".
- **Quick checks** → still required, still prediction-form: "Before reading on — which of these two dates comes first, and why does the order matter?" / "Predict: does this argument commit the fallacy from Section 2?"
- **Length** → use the same target-based completion standard. Non-code chapters need worked applications and clear reasoning, not a code-derived line count.

What does NOT transfer: run/test commands and compiler-output blocks. Everything else does.

## Content Check Before Delivery

Apply `content-evidence.md`: check claims and answer keys, reproduce calculations, and verify representative executable examples. State unrun results as expected. Confirm that every target has explanation and practice evidence; headings and length alone cannot establish teaching quality.
