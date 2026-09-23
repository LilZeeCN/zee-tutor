# Interleaved Review Sessions

Low-stakes retrieval practice between chapters — lighter than a full quiz, focused on mixing concepts from multiple chapters.

**Basis:** Interleaving can help learners distinguish which method applies, with benefits depending on subject and task (Rohrer & Taylor 2007; Rohrer et al. 2015). Use it when there are meaningful concepts to discriminate; difficulty alone does not prove effectiveness.

## What Interleaved Reviews Are

Interleaved reviews are **short practice sessions** (not formal quizzes) that mix retrieval exercises from 2–3 recently studied chapters. They are:

- **Low-stakes:** No scoring, no impact on `progress.md` mastery tracking.
- **Retrieval-based:** Every exercise asks the learner to recall from memory; tell the learner the session works best with the chapters closed.
- **Discrimination-focused:** At least 1 exercise requires choosing between similar concepts from different chapters.
- **Short:** 6–8 exercises, sized to fit a brief session.

## When to Generate

1. Every 2–3 chapters (configured in `syllabus.md` Practice Schedule).
2. When review dates for 2+ chapters fall due at the same time (per `refs/spaced-repetition.md`).
3. On learner request.

## File Format

```markdown
# Interleaved Review {NN}
- Source chapters: [[chapters/01-topic]], [[chapters/03-topic]]
- Date generated: YYYY-MM-DD
- Estimated time: 10 min

## Exercise 1: {Title}
**Type:** brain-dump | discrimination | error-correction | free-recall
**Source:** [[chapters/01-topic]]
**Prompt:** {The exercise prompt}

---
## Exercise 2: ...
```

Save to `notes/review-interleaved-{NN}.md`.

## Exercise Types

### Brain Dump
"Write down everything you remember about {concept from Ch N}."
- Tests breadth of recall.
- Reveals what the learner has retained vs. forgotten.

### Discrimination
"For each scenario, identify which concept applies and explain why."
- Presents 2–3 short scenarios that could belong to different chapters.
- The learner must identify the relevant concept **before** solving.
- This is the highest-value exercise type (Rohrer et al., 2015).

### Error Correction
"This code/solution has a bug related to {concept from Ch M}. Find and fix it."
- Tests debugging ability and conceptual understanding simultaneously.
- The error must be a realistic misconception, not a trick.

### Free Recall
"Explain {concept} in your own words without looking at the chapter."
- Tests depth of understanding.
- If the learner can only recite definitions, they have surface familiarity.

## Design Rules

1. **6–8 exercises** per review session.
2. At least **2 different exercise types** must be used.
3. At least **1 discrimination exercise** — this is the core value of interleaving.
4. **2–3 source chapters** represented (at least 2).
5. **All exercises are retrieval-based** — answerable from memory, no exercise should depend on having the chapter open.
6. **No scoring.** The tutor reviews answers in chat and discusses what was remembered and what was missed.
7. Results are **not** written to `progress.md` by default. If a clear strength or weakness emerges, tell the learner and offer to record it; write to `progress.md` only when the learner agrees (consistent with SKILL.md's file-write rules for chat).

## How to Run

1. Present exercises one at a time or in small groups (2–3 at a time).
2. The learner writes or says their answers.
3. The tutor discusses each answer — what was correct, what was missed, what was partially remembered.
4. Use CLARIFY mode persona: patient, focused on resolving gaps, willing to stay with a concept until it lands.
5. Do not generate a formal score. Note patterns in chat ("you remembered Chapter 01 well but struggled with Chapter 03 concepts") and offer to record a clear pattern in `progress.md`; write only if the learner agrees.

## Syllabus Integration

Add to the Practice Schedule in `syllabus.md`:

```markdown
### Interleaved Reviews
| Review | After Ch | Source Chapters | Exercise Types |
|--------|----------|-----------------|----------------|
| 1 | Ch 04 | Ch 01–03 | discrimination, brain-dump |
| 2 | Ch 07 | Ch 04–06 | error-correction, free-recall |
| 3 | Ch 10 | Ch 07–09 | discrimination, free-recall |
```

## Goal-Type Adaptation

Adapt exercise-type emphasis to the course goal per the goal-type table in `SKILL.md` (exam → more discrimination; understanding → more free-recall; engineering → more error-correction with realistic cross-chapter code; balanced → mix).
