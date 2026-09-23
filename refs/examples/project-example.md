# Project Example — `projects/proj-01-mini-kv-store/`

> **How to read this file:** it shows the complete generated contents of ONE
> project directory. Each generated file appears below as a fenced block labeled
> with its path. When generating a real project, write each block to its own
> file — never put the directory tree or the other files' contents inside the
> learner's README.md.

This is a **structured-tier** example: module skeletons and core tests are
provided; hint/constraint scaffolding and edge-case tests are deliberately
absent — the learner writes the edge-case tests listed per milestone.

Scaffold verified: compiles out of the box, all 7 provided milestone tests fail
on `todo!()` panics until implemented, and pass with a correct implementation.
`cargo test m1` / `m2` / `m3` filter to exactly each milestone's provided tests.

After extracting the files, make the scripts executable: `chmod +x starter/run.sh starter/test.sh`.

## Directory Layout

```
projects/proj-01-mini-kv-store/
├── README.md
├── starter/
│   ├── src/
│   │   ├── main.rs               ← editable: REPL loop (Milestone 3)
│   │   ├── lib.rs                ← frozen: module declarations
│   │   ├── store.rs              ← editable: Store struct + methods
│   │   └── command.rs            ← editable: parse_cmd
│   ├── tests/
│   │   ├── m1_store_basics.rs    ← frozen: Milestone 1 tests (3)
│   │   ├── m2_delete_list.rs     ← frozen: Milestone 2 core tests (2)
│   │   ├── m3_parse_commands.rs  ← frozen: Milestone 3 core tests (2)
│   │   └── learner_tests.rs      ← editable: the learner's edge-case tests
│   ├── run.sh                    ← frozen: runs `cargo run`
│   ├── test.sh                   ← frozen: runs `cargo test`
│   └── Cargo.toml                ← frozen: project manifest
├── reviews/                      ← generated only when requested
└── solution/                     ← generated only when requested
```

## File: `README.md`

````markdown
# Project 1: Mini Key-Value Store

> Chapters: [[chapters/03-ownership]], [[chapters/04-borrowing-and-references]], [[chapters/05-structs-and-enums]], [[chapters/06-collections]], [[chapters/07-error-handling]], [[chapters/08-pattern-matching]]
> Difficulty: structured
> Estimated time: 3-4 hours
> Editable paths: `starter/src/` (except `lib.rs`), `starter/tests/learner_tests.rs`
> Frozen paths: `starter/src/lib.rs`, `starter/tests/m1_store_basics.rs`, `starter/tests/m2_delete_list.rs`, `starter/tests/m3_parse_commands.rs`, `starter/run.sh`, `starter/test.sh`
> Check command: `cd starter && ./test.sh`

Core tests are provided. Each milestone below lists edge cases you must write
tests for yourself, in `starter/tests/learner_tests.rs`.

## Overview

You're building `minidb` — an in-memory key-value store with a command-line
interface. This is the kind of component that sits inside every real system:
caches, config stores, session backends. Your implementation supports `SET`,
`GET`, `DELETE`, and `LIST` commands and handles bad input gracefully.

The project ties together structs and enums (the store and the command type),
collections (the storage map), error handling (missing keys, bad input), and
pattern matching (turning a raw input line into a typed command).

## Architecture

```
┌─────────────┐     ┌──────────────┐     ┌────────────┐
│   CLI loop  │────→│  parse_cmd() │────→│   Store    │
│  (main.rs)  │     │ (command.rs) │     │ (store.rs) │
└─────────────┘     └──────────────┘     └────────────┘
       ↑                                       │
       └──────── formatted response ←──────────┘
```

- `store.rs` — the `Store` struct: owned storage, get/set/delete/list methods
- `command.rs` — the `Command` enum and `parse_cmd()`
- `main.rs` — read-eval-print loop dispatching commands to the store

## Milestones

### Milestone 1: Store basics
**Goal:** A working `Store` that can set and get values.
**Requirements:**
1. Choose and define the internal storage field ([[chapters/06-collections]])
2. `Store::new()` creates an empty store
3. `set` inserts or overwrites; `get` returns `Option<&str>` without cloning

**Checkpoint:** `cargo test m1` — 3 tests pass.

### Milestone 2: Delete and list
**Goal:** Full CRUD plus a deterministic listing.
**Requirements:**
1. `delete` returns `Result<String, StoreError>` — the removed value, or `KeyNotFound` ([[chapters/07-error-handling]])
2. `list` returns all pairs sorted by key
3. Write tests in `tests/learner_tests.rs` covering these edge cases:
   - after `delete`, `get` on the same key returns `None`
   - `delete` on a missing key returns `Err(StoreError::KeyNotFound)` carrying that key's name

**Checkpoint:** `cargo test m2` — 2 provided tests pass; your 2 edge-case tests
are written and pass.

### Milestone 3: Command parsing and REPL
**Goal:** An interactive command loop.
**Requirements:**
1. `parse_cmd` turns an input line into a `Command` using `match` on the token slice ([[chapters/08-pattern-matching]])
2. Commands are case-insensitive; wrong argument counts and unknown commands return `Err`, never panic
3. REPL loop in `main.rs`: read line → parse → execute → print → repeat; `QUIT` exits
4. Write tests in `tests/learner_tests.rs` covering these edge cases:
   - an unknown command such as `EXPLODE now` returns `Err` and does not panic
   - wrong argument counts (`SET onlykey`, `GET`, an empty line) all return `Err`

**Checkpoint:** `cargo test m3` — 2 provided tests pass; your 2 edge-case tests
pass. Then `./run.sh`, type `SET name Alice`, then `GET name` → prints `Alice`;
`QUIT` exits cleanly.

## Input Bridge

The terminal input API is supporting material. `std::io::stdin().read_line(&mut line)` appends input into a mutable `String` and returns the byte count in a `Result`; zero bytes means end of input. Start with `String::new()` for each iteration, handle an I/O error, then pass the line to the parser. The target work is command dispatch, not discovering terminal setup.

## Design Decisions

- `set` takes `&str` and stores owned `String`s. Why borrow at the API boundary but own inside? What would change for callers if `set` took `String`? Review [[chapters/03-ownership]] and [[chapters/04-borrowing-and-references]].
- `delete` returns `Result<String, StoreError>`, but `get` returns `Option<&str>`. Why is a missing key an *error* for one and a *normal outcome* for the other? When would you choose each? Review [[chapters/07-error-handling]].
- `get` returns `Option<&str>` — where should `None` become the user-facing "key not found" message: inside `Store`, or in the REPL loop? What does each choice do to `Store`'s reusability?

## Stretch Goals

- `KEYS prefix` command — list only keys starting with a prefix ([[chapters/06-collections]])
- Make the store generic over the value type: `Store<V>` (preview of [[chapters/09-traits-and-generics]])
- Sketch what a `Store<'a>` with *borrowed* keys would look like and why it's hard (preview of [[chapters/10-lifetimes]])

## Submission

When done, tell the tutor. The project is reviewed milestone by milestone.
A requested review includes recording its result in `progress.md` or `reviews/`; ordinary coaching remains chat-only.
````

## File: `starter/Cargo.toml`

```toml
[package]
name = "minidb"
version = "0.1.0"
edition = "2021"
```

## File: `starter/src/lib.rs`

```rust
// Frozen — do not modify. Declares the library modules the tests import.
pub mod command;
pub mod store;
```

## File: `starter/src/store.rs`

```rust
// Provided: StoreError is pre-written because Milestone 2's target skill is
// RETURNING and HANDLING Results (Ch 07), not designing the error type.
#[derive(Debug, PartialEq)]
pub enum StoreError {
    KeyNotFound(String),
}

impl std::fmt::Display for StoreError {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        match self {
            StoreError::KeyNotFound(key) => write!(f, "key not found: {}", key),
        }
    }
}

// Structured tier: signatures are provided because the frozen tests call them;
// TODOs carry only the target and the concept. No hints, no per-function docs.
pub struct Store {
    // TODO: Define the internal storage field (Milestone 1).
    // Why: Practices choosing an owned collection for owned data — Ch 06.
}

impl Store {
    pub fn new() -> Self {
        // TODO: Return an empty Store (Milestone 1).
        // Why: Struct initialization — Ch 05.
        todo!()
    }

    pub fn set(&mut self, key: &str, value: &str) {
        // TODO: Store owned copies of key and value; overwriting leaves one value (Milestone 1).
        // Why: Owned storage behind a borrowing API — Ch 03/04 meet Ch 06.
        todo!()
    }

    pub fn get(&self, key: &str) -> Option<&str> {
        // TODO: Return a borrowed reference to the value, or None — no cloning (Milestone 1).
        // Why: Borrowing for read-only access — Ch 04.
        todo!()
    }

    pub fn delete(&mut self, key: &str) -> Result<String, StoreError> {
        // TODO: Remove the key; return the owned value or KeyNotFound (Milestone 2).
        // Why: Result-based error handling — Ch 07.
        todo!()
    }

    pub fn list(&self) -> Vec<(&str, &str)> {
        // TODO: Collect all pairs sorted by key — no cloning (Milestone 2).
        // Why: Iterating and collecting borrowed views — Ch 06.
        todo!()
    }
}
```

## File: `starter/src/command.rs`

```rust
// Provided: Command is the fixed interface between parser and REPL — Milestone 3's
// target skill is pattern matching, not API design.
#[derive(Debug, PartialEq)]
pub enum Command {
    Set(String, String),
    Get(String),
    Delete(String),
    List,
    Quit,
}

pub fn parse_cmd(input: &str) -> Result<Command, String> {
    // TODO: Split the input into tokens and match them into a Command (Milestone 3).
    // Why: Practices destructuring a token slice with match — Ch 08.
    todo!()
}
```

## File: `starter/src/main.rs`

```rust
use minidb::command::{parse_cmd, Command};
use minidb::store::Store;

fn main() {
    let mut store = Store::new();
    println!("minidb — SET key value | GET key | DELETE key | LIST | QUIT");

    // TODO: Implement the REPL loop (Milestone 3).
    // Why: Integrates parsing, store calls, and error display into one flow — Ch 07, Ch 08.
    todo!()
}
```

## File: `starter/tests/m1_store_basics.rs`

```rust
// Frozen — do not modify. Milestone 1: store basics.
use minidb::store::Store;

#[test]
fn m1_set_then_get_returns_the_value() {
    let mut store = Store::new();
    store.set("name", "Alice");
    assert_eq!(store.get("name"), Some("Alice"));
}

#[test]
fn m1_set_overwrites_existing_value() {
    let mut store = Store::new();
    store.set("key", "old");
    store.set("key", "new");
    assert_eq!(store.get("key"), Some("new"));
}

#[test]
fn m1_get_missing_key_returns_none() {
    let store = Store::new();
    assert_eq!(store.get("nope"), None);
}
```

## File: `starter/tests/m2_delete_list.rs`

```rust
// Frozen — do not modify. Milestone 2 core tests.
// Edge cases (deleted key is gone; missing key reports KeyNotFound) are YOURS
// to test — see README Milestone 2 and write them in learner_tests.rs.
use minidb::store::Store;

#[test]
fn m2_delete_returns_the_owned_value() {
    let mut store = Store::new();
    store.set("key", "value");
    assert_eq!(store.delete("key"), Ok("value".to_string()));
}

#[test]
fn m2_list_returns_pairs_sorted_by_key() {
    let mut store = Store::new();
    store.set("b", "2");
    store.set("a", "1");
    store.set("c", "3");
    assert_eq!(store.list(), vec![("a", "1"), ("b", "2"), ("c", "3")]);
}
```

## File: `starter/tests/m3_parse_commands.rs`

```rust
// Frozen — do not modify. Milestone 3 core tests.
// Edge cases (unknown commands; wrong argument counts) are YOURS to test —
// see README Milestone 3 and write them in learner_tests.rs.
use minidb::command::{parse_cmd, Command};

#[test]
fn m3_parse_set_with_key_and_value() {
    assert_eq!(
        parse_cmd("SET name Alice"),
        Ok(Command::Set("name".to_string(), "Alice".to_string()))
    );
}

#[test]
fn m3_parse_is_case_insensitive() {
    assert_eq!(parse_cmd("get name"), Ok(Command::Get("name".to_string())));
    assert_eq!(parse_cmd("list"), Ok(Command::List));
    assert_eq!(parse_cmd("Quit"), Ok(Command::Quit));
}
```

## File: `starter/tests/learner_tests.rs`

```rust
// Editable — YOUR edge-case tests live here.
// Each README milestone lists the cases to cover. Name every test after the
// behavior it verifies (e.g. `deleted_key_is_gone`), not `test_1`.
//
// Useful imports when you start:
// use minidb::store::{Store, StoreError};
// use minidb::command::{parse_cmd, Command};
```

## File: `starter/run.sh`

```bash
#!/bin/bash
# Frozen — do not modify.
set -euo pipefail
cd "$(dirname "$0")"
cargo run --offline
```

## File: `starter/test.sh`

```bash
#!/bin/bash
# Frozen — do not modify.
set -euo pipefail
cd "$(dirname "$0")"
cargo test --offline
```
