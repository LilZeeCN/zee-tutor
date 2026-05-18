# Interleaved Review Sessions

Low-stakes retrieval practice between chapters — lighter than a full quiz, focused on mixing concepts from multiple chapters.

## Evidence Foundation

- **Rohrer & Taylor (2007)** — Mixed practice improves discrimination between concepts. Learners who practiced with shuffled problems outperformed those who practiced blocked problems on delayed tests.
- **Rohrer et al. (2015)** — 25% improvement on delayed tests from interleaved practice. The effect is robust across ability levels.
- **Bjork & Bjork (2011)** — Interleaving is a "desirable difficulty" — it feels harder during practice but produces stronger, more flexible memory traces.

## What Interleaved Reviews Are

Interleaved reviews are **short practice sessions** (not formal quizzes) that mix retrieval exercises from 2–4 recently studied chapters. They are:

- **Low-stakes:** No scoring, no impact on `progress.md` mastery tracking.
- **Retrieval-based:** All exercises require the learner to recall from memory, not look at chapters.
- **Discrimination-focused:** At least 1 exercise requires choosing between similar concepts from different chapters.
- **Short:** 8–12 minutes, 6–8 exercises.

## When to Generate

1. After every 3–4 chapters (configured in `syllabus.md` Practice Schedule).
2. When the spaced repetition algorithm (see `refs/spaced-repetition.md`) schedules reviews for concepts from 2+ chapters at the same time.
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
4. At least **2 source chapters** represented.
5. **No exercise should require looking at a chapter.** All are retrieval-based.
6. **No scoring.** The tutor reviews answers in chat (CLARIFY mode) and discusses what was remembered and what was missed.
7. After the review, update concept-level review status in `progress.md` if the learner demonstrates clear mastery or clear weakness on specific concepts.

## How to Run

1. Present exercises one at a time or in small groups (2–3 at a time).
2. The learner writes or says their answers.
3. The tutor discusses each answer — what was correct, what was missed, what was partially remembered.
4. Use CLARIFY mode persona: patient, focused on resolving gaps, willing to stay with a concept until it lands.
5. Do not generate a formal score. Note patterns ("you remembered Chapter 01 well but struggled with Chapter 03 concepts") and update `progress.md` only if the pattern is clear enough to change review schedules.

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

### `exam`
- More discrimination exercises (test concept identification under pressure).
- Include time-boxed exercises.

### `understanding`
- More free-recall exercises (test depth of understanding).
- Discuss connections between concepts from different chapters.

### `engineering`
- More error-correction exercises (test debugging skills).
- Use realistic code scenarios that cross chapter boundaries.

### `balanced`
- Mix all exercise types.
