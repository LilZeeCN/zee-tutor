# Index and Log Format Specification

Two files maintain the course's navigational and historical record.

---

## index.md — Content Catalog

Every generated page must be listed here with a relative link, one-line summary, and date added.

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
```

### Rules

1. Entries are ordered by type (Syllabus → Chapters → Notes → Labs → Projects), then chronologically within each type.
2. Every generated file must have an entry. If a file is generated but not in the index, the wiki is out of sync.
3. Summaries should be informative, not just the title. "Ownership vs borrowing in practice" is better than "Lab 1".
4. Use relative links from the course root.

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
- Lab generated
- Lab completed / reviewed
- Project generated
- Project milestone completed
- Project reviewed
- Chapter revised (include reason)
- Progress updated (if significant, e.g. re-quiz passed)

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
- 2026-04-28 — Re-quiz: 02-functions — 5/5 (mastered)
```

### Rules

1. Append only. Never delete or edit existing entries.
2. One event per line. Keep descriptions concise but specific.
3. Date is mandatory. Use YYYY-MM-DD format.
4. Include file paths or identifiers so entries are traceable.
