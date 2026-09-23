# Index and Log Format Specification

Two files maintain the course's navigational and historical record.

---

## Linking & File Naming (single authority for the whole wiki)

**File naming:**
- Chapters: `chapters/NN-slug.md` (zero-padded: `chapters/03-ownership.md`)
- Quizzes: `notes/quiz-NN-{chapter-slug}.md` (e.g. `notes/quiz-03-ownership.md`)
- Re-quizzes: append `-requiz-NN` (zero-padded): `notes/quiz-03-ownership-requiz-01.md`
- Diagnostic quiz: `notes/diagnostic-NN.md` (zero-padded; usually just `diagnostic-01.md`)
- Interleaved reviews: `notes/review-interleaved-NN.md`
- Labs: `labs/lab-NN-slug/` with `README.md` as the main file
- Projects: `projects/proj-NN-slug/` with `README.md` as the main file

**Links:**
- Inside wiki content (chapters, quizzes, labs, projects): wiki-links with directory prefix — `[[chapters/03-ownership]]`. Never omit the directory.
- Inside `index.md`: relative markdown links from the course root — `[03. Ownership](chapters/03-ownership.md)`.

---

## index.md — Content Catalog

List each chapter, assessment/review note, and practice package here with a relative link, one-line summary, and date added. A practice package is indexed through its README; its scaffold files need not become separate catalog entries. The index, log, and progress dashboard do not index themselves.

### Structure

```markdown
# Course Index

## Syllabus
- [Syllabus](syllabus.md) — Course roadmap with {N} chapters. *2026-04-20*

## Chapters
- [01. {Title}](chapters/01-{slug}.md) — One-line summary. *2026-04-20*
- [02. {Title}](chapters/02-{slug}.md) — One-line summary. *2026-04-21*

## Notes
- [Quiz: {Topic}](notes/quiz-01-{slug}.md) — 5 questions on {topic}. Score: 4/5. *2026-04-21*

## Labs
- [Lab 1: {Title}](labs/lab-01-{slug}/README.md) — One-line summary. *2026-04-22*

## Projects
- [Project 1: {Title}](projects/proj-01-{slug}/README.md) — One-line summary. *2026-04-25*

## Refs
- [{Title}](refs/{file}) — External reference provided by the learner. *2026-04-23*
```

The Notes section lists every file in `notes/`: quizzes, re-quizzes, the diagnostic quiz, and interleaved reviews. The Refs section exists only if the learner has provided external references.

### Rules

1. Entries are ordered by type (Syllabus → Chapters → Notes → Labs → Projects → Refs), then chronologically within each type.
2. Every chapter, note, and practice package must have an entry. If one is generated but missing from the index, the wiki is out of sync.
3. Summaries are informative, not just the title ("Ownership vs borrowing in practice" beats "Lab 1"); link format follows the Linking & File Naming section above.
4. A quiz entry's Score is updated after the quiz is taken or re-taken; all other fields stay unchanged.
5. An entry's date is the date added — never changed. Keep revision history in `log.md`; change the index summary only when the chapter scope changes.

---

## log.md — Activity Log

Append-only chronological record. One line per event. Useful for tracing what happened across conversations.

### Format

```markdown
- YYYY-MM-DD — {Event description}
```

### Event Types

Log these events:
- Course initialized (syllabus generated)
- Chapter generated
- Quiz generated
- Quiz taken (include score)
- Diagnostic quiz taken (include starting-chapter decision)
- Re-quiz taken (include score and cleared/mastered outcome)
- Maintenance review completed
- Interleaved review completed
- Lab generated
- Lab completed / reviewed
- Project generated
- Project milestone completed
- Project reviewed
- Chapter revised (include reason)
- Language switched (include old → new)
- Course completed
- Progress updated (if significant)

### Examples

```markdown
- 2026-04-20 — Course initialized: Rust Fundamentals, 12 chapters, goal: engineering
- 2026-04-20 — Generated syllabus.md
- 2026-04-20 — Generated chapters/01-variables-and-types.md
- 2026-04-21 — Generated chapters/03-ownership.md
- 2026-04-21 — Generated notes/quiz-03-ownership.md
- 2026-04-21 — Quiz taken: 03-ownership — 4/5
- 2026-04-22 — Generated labs/lab-01-name-registry/
- 2026-04-25 — Lab 01 review: passed, no clone calls, idiomatic signatures
- 2026-04-28 — Re-quiz: 02-functions — 5/5 (legacy-policy event)
```

### Rules

1. Append only. Never delete or edit existing entries.
2. One event per line. Keep descriptions concise but specific.
3. Date is mandatory. Use YYYY-MM-DD format.
4. Include file paths or identifiers so entries are traceable.

## Completed Assessment Events

Keep the readable event in the course language. New completed quiz/re-quiz, diagnostic, and maintenance events also append a small HTML comment for unambiguous checks. Generation and ordinary activity entries need no metadata.

```markdown
- 2026-07-20 — 第01章测验完成，5/5。 <!-- zee-tutor: {"event":"quiz","chapter":1,"note":"notes/quiz-01-topic.md","score":5,"policy":"retrieval-v2","independent":true,"transfer":true} -->
- 2026-07-23 — 第01章重测完成，4/5。 <!-- zee-tutor: {"event":"requiz","chapter":1,"note":"notes/quiz-01-topic-requiz-01.md","score":4,"policy":"retrieval-v2","independent":true,"transfer":true} -->
- 2026-07-18 — 诊断 3/3，从第02章开始；具体证据见诊断记录。 <!-- zee-tutor: {"event":"diagnostic","score":3,"total":3,"start_chapter":2,"note":"notes/diagnostic-01.md"} -->
- 2026-08-30 — 第01章维护复习通过。题1：{核心问题}；答：{原话}；判定：正确。题2：{迁移问题}；答：{原话}；判定：正确。作答条件：独立。 <!-- zee-tutor: {"event":"maintenance","chapter":1,"result":"pass","policy":"retrieval-v2"} -->
```

- Date is the actual completion date; events stay chronological, with same-day events in execution order.
- `event` is `quiz`, `requiz`, `diagnostic`, or `maintenance`; never label a generated/unfinished attempt completed.
- Quiz/re-quiz `note` points to its existing completed note; `score` is an integer from 0 to 5, matching its five judgments. `independent` and `transfer` are booleans backed by conditions and a marked, correctly answered transfer question in that note. A missing rating is not assistance. Set `independent:false` after hints/open-book use.
- A diagnostic records its actual `total` (3–5) and score; `start_chapter` is placement, not a mastered chapter.
- Maintenance uses `result:pass` or `result:fail` with readable question/answer evidence and no /5 score.
- Never add flags or edit old logs to fabricate stronger evidence. The checker recognizes old English/Chinese events under the legacy scheduling policy; new `retrieval-v2` events take effect from their completion onward.
- Keep the path of each completed note in one completion event. Do not append a second completion event when merely explaining or correcting a previous result; append an ordinary correction note instead.
