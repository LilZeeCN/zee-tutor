# Project 1: Mini Key-Value Store

> Chapters: [[chapters/03-ownership]], [[chapters/04-borrowing-and-references]], [[chapters/05-structs-and-enums]], [[chapters/06-collections]], [[chapters/07-error-handling]]
> Difficulty: intermediate
> Estimated time: 3-4 hours

## Overview

You're building `minidb` — a simple in-memory key-value store with a command-line interface. This is the kind of component that sits inside every real system: caches, config stores, session backends. Your implementation will support `GET`, `SET`, `DELETE`, and `LIST` commands, handle errors gracefully, and manage ownership of stored values without cloning everything.

This project ties together ownership (who owns the stored data?), borrowing (how do lookups work without taking ownership?), structs (the store itself), collections (HashMap), and error handling (what happens when a key doesn't exist?).

## Architecture

```
┌─────────────┐     ┌──────────────┐     ┌────────────┐
│   CLI loop  │────→│  parse_cmd() │────→│   Store    │
│  (main.rs)  │     │  → Command   │     │  HashMap   │
└─────────────┘     └──────────────┘     └────────────┘
       ↑                                       │
       └──────── formatted response ←──────────┘
```

- `main.rs` — read-eval-print loop, calls `parse_cmd`, dispatches to `Store`
- `store.rs` — the `Store` struct wrapping a `HashMap<String, String>`, methods for get/set/delete/list
- `command.rs` — `Command` enum, `parse_cmd()` function

## Milestones

### Milestone 1: Store basics
**Goal:** A working `Store` that can set and get values.
**Requirements:**
1. `Store::new()` creates an empty store
2. `store.set("key", "value")` inserts or overwrites
3. `store.get("key")` returns `Option<&str>` (borrow, don't clone)
4. Write 3 unit tests: set+get, overwrite, get-missing-key

**Checkpoint:** `cargo test m1` — 3 tests pass.

### Milestone 2: Delete and list
**Goal:** Full CRUD + listing.
**Requirements:**
1. `store.delete("key")` returns `Result<String, StoreError>` — returns the removed value or an error
2. `store.list()` returns an iterator over all key-value pairs
3. Define `StoreError` enum with at least `KeyNotFound` variant

**Checkpoint:** `cargo test m2` — 5 tests pass (including error cases).

### Milestone 3: CLI interface
**Goal:** Interactive command loop.
**Requirements:**
1. Parse user input into a `Command` enum: `Set(key, value)`, `Get(key)`, `Delete(key)`, `List`, `Quit`
2. REPL loop: read line → parse → execute → print result → repeat
3. Handle parse errors with a user-friendly message, not a panic

**Checkpoint:** Run the binary, type `SET name Alice`, then `GET name` → prints `Alice`.

### Milestone 4: Persistence (optional but recommended)
**Goal:** Save and load store to/from a file.
**Requirements:**
1. `store.save("data.txt")` writes all key-value pairs
2. `Store::load("data.txt")` reads them back
3. The REPL auto-saves on `Quit`

**Checkpoint:** Set some values, quit, restart, `LIST` shows them.

## Design Decisions

- **Should `get` return a clone or a reference?** Think about ownership: if you clone, the caller owns a copy. If you borrow, you need lifetimes. Which is simpler for a REPL? Which is more efficient? Review [[chapters/04-borrowing-and-references]].
- **How do you handle the user typing garbage?** `parse_cmd` needs to return a `Result`. What's the error type — a String? A custom enum? Review [[chapters/07-error-handling]].
- **Should `Store` own the strings or borrow them?** For this project, owning is simpler. But think about when you'd want `Store<'a>` with borrowed keys.

## Stretch Goals

- Add a `TTL` (time-to-live) per key — entries expire after N seconds
- Add `KEYS pattern` command with glob matching
- Make it multi-threaded: one thread for the REPL, one for an expiry sweeper (preview of [[chapters/10-concurrency]])

## Submission

When done, tell the tutor. The project will be reviewed milestone by milestone and the result logged to progress.md.
