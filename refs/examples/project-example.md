# Project 1: Mini Key-Value Store

> Chapters: [[chapters/03-ownership]], [[chapters/04-borrowing-and-references]], [[chapters/05-structs-and-enums]], [[chapters/06-collections]], [[chapters/07-error-handling]]
> Difficulty: intermediate
> Estimated time: 3-4 hours
> Editable paths: `starter/src/`
> Frozen paths: `starter/tests/`, `starter/provided/`, `starter/run.sh`, `starter/test.sh`
> Check command: `cd starter && ./test.sh`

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

---

## Full Directory Structure (Quality Standard)

```
projects/proj-01-mini-kv-store/
├── README.md                 ← this file
├── starter/
│   ├── src/
│   │   ├── main.rs           ← editable: REPL loop
│   │   ├── store.rs          ← editable: Store struct + methods
│   │   └── command.rs        ← editable: Command enum + parser
│   ├── tests/
│   │   ├── m1_store_basics.rs   ← frozen: Milestone 1 tests
│   │   └── m2_delete_list.rs    ← frozen: Milestone 2 tests
│   ├── provided/
│   │   └── (none)
│   ├── run.sh                ← frozen: runs `cargo run`
│   ├── test.sh               ← frozen: runs `cargo test`
│   └── Cargo.toml            ← frozen: project manifest
├── reviews/
└── solution/
```

### starter/src/store.rs (scaffold)

```rust
// TODO: Define StoreError enum.
// Why: Practices error type design — Ch 07.
// Hint: What can go wrong? At minimum: key not found.
// Constraint: Must implement std::fmt::Display.

pub struct Store {
    // TODO: Define internal storage.
    // Why: Practices choosing owned collections — Ch 06.
    // Hint: Need to map String keys to String values.
    // Constraint: Field must be private.
}

impl Store {
    pub fn new() -> Self {
        // TODO: Return an empty Store.
        // Why: Practices struct initialization — Ch 05.
        todo!()
    }

    pub fn set(&mut self, key: String, value: String) {
        // TODO: Insert or overwrite the key-value pair.
        // Why: Practices ownership transfer into a collection — Ch 03, Ch 06.
        // Constraint: Must take ownership of both key and value.
        todo!()
    }

    pub fn get(&self, key: &str) -> Option<&str> {
        // TODO: Return a borrowed reference to the value, or None.
        // Why: Practices borrowing for read-only access — Ch 04.
        // Constraint: Must not clone. Return type is &str, not String.
        todo!()
    }

    pub fn delete(&mut self, key: &str) -> Result<String, StoreError> {
        // TODO: Remove the key, return the owned value or an error.
        // Why: Practices Result-based error handling — Ch 07.
        // Constraint: Must return ownership of the removed String.
        todo!()
    }

    pub fn list(&self) -> impl Iterator<Item = (&String, &String)> {
        // TODO: Return an iterator over all key-value pairs.
        // Why: Practices returning borrowed iterators — Ch 04, Ch 06.
        // Constraint: Must not allocate or clone.
        todo!()
    }
}
```

### starter/src/command.rs (scaffold)

```rust
pub enum Command {
    Set(String, String),
    Get(String),
    Delete(String),
    List,
    Quit,
}

pub fn parse_cmd(input: &str) -> Result<Command, String> {
    // TODO: Parse a string like "SET key value" into a Command.
    // Why: Practices enum construction and string parsing — Ch 05, Ch 06.
    // Hint: split_whitespace() gives you an iterator of &str slices.
    // Constraint: Must return Err for invalid input. Never panic.
    todo!()
}
```

### starter/src/main.rs (scaffold)

```rust
mod store;
mod command;

use store::Store;
use command::{Command, parse_cmd};

fn main() {
    let mut store = Store::new();
    println!("minidb — type HELP for commands, QUIT to exit");

    // TODO: Implement the REPL loop.
    // Why: Practices I/O, loops, and error handling integration — Ch 02, Ch 07.
    // Hint: std::io::stdin().read_line(&mut buf) reads a line.
    // Constraint: Must handle parse errors gracefully (print message, continue).
    // Constraint: Must print results clearly for GET, DELETE, LIST.
    todo!()
}
```

### starter/tests/m1_store_basics.rs (frozen)

```rust
// Frozen — do not modify.
// Milestone 1 tests: Store basics (set, get)

// use minidb::store::Store;

#[test]
fn m1_set_and_get() {
    let mut store = Store::new();
    store.set("name".to_string(), "Alice".to_string());
    assert_eq!(store.get("name"), Some("Alice"));
}

#[test]
fn m1_overwrite() {
    let mut store = Store::new();
    store.set("key".to_string(), "old".to_string());
    store.set("key".to_string(), "new".to_string());
    assert_eq!(store.get("key"), Some("new"));
}

#[test]
fn m1_get_missing_key() {
    let store = Store::new();
    assert_eq!(store.get("nonexistent"), None);
}
```

### starter/tests/m2_delete_list.rs (frozen)

```rust
// Frozen — do not modify.
// Milestone 2 tests: Delete and list

#[test]
fn m2_delete_existing() {
    let mut store = Store::new();
    store.set("key".to_string(), "value".to_string());
    let result = store.delete("key");
    assert!(result.is_ok());
    assert_eq!(result.unwrap(), "value");
    assert_eq!(store.get("key"), None);
}

#[test]
fn m2_delete_missing() {
    let mut store = Store::new();
    let result = store.delete("nope");
    assert!(result.is_err());
}
```

### starter/Cargo.toml (frozen)

```toml
[package]
name = "minidb"
version = "0.1.0"
edition = "2021"

[[bin]]
name = "minidb"
path = "src/main.rs"

[lib]
name = "minidb"
path = "src/store.rs"
```

### starter/run.sh (frozen)

```bash
#!/bin/bash
cargo run
```

### starter/test.sh (frozen)

```bash
#!/bin/bash
cargo test
```
