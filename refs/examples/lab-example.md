# Lab 1: The Name Registry

> Chapters: [[chapters/03-ownership]], [[chapters/04-borrowing-and-references]]
> Difficulty: beginner
> Estimated time: 30-45 min
> Editable paths: `starter/src/`
> Frozen paths: `starter/tests/`, `starter/provided/`, `starter/run.sh`, `starter/test.sh`
> Check command: `cd starter && ./test.sh`

## Objective

Build a simple name registry that stores names and lets you look them up. This lab forces you to think about when to transfer ownership vs. when to borrow — the central tension of Rust chapters 3 and 4.

## Requirements

1. Create a `Registry` struct that stores names in a `Vec<String>`.
2. Implement `fn add(&mut self, name: String)` — adds a name to the registry.
3. Implement `fn contains(&self, name: &str) -> bool` — checks if a name exists.
4. Implement `fn all_names(&self) -> &[String]` — returns a borrowed slice of all names.
5. In `main()`, add 3 names, check for one that exists and one that doesn't, and print all names.
6. The program must compile and run with `cargo run` producing correct output.

## Hints

<details><summary>Hint 1: Struct definition</summary>

```rust
struct Registry {
    names: Vec<String>,
}
```
Start here. Then add an `impl Registry` block with the three methods.
</details>

<details><summary>Hint 2: The contains method</summary>

`&str` and `String` compare naturally in Rust. You can iterate over the Vec and use `==`:
```rust
self.names.iter().any(|n| n == name)
```
</details>

<details><summary>Hint 3: Returning a slice</summary>

A `Vec<String>` can be borrowed as `&[String]` — just return `&self.names`.
</details>

## Stretch Goals

- Add a `fn remove(&mut self, name: &str) -> bool` method that removes a name and returns whether it existed.
- Make the registry reject duplicate names in `add()`.
- Add a `fn find_starting_with(&self, prefix: &str) -> Vec<&str>` method — note the lifetime implications of returning borrowed data.

## Completion

When done, tell the tutor and share your code. It will be reviewed for:
- Correct use of ownership (`String`) vs. borrowing (`&str`) in method signatures
- Whether the code compiles with no `.clone()` calls (aim for zero)
- Clean idiomatic Rust style

---

## Full Directory Structure (Quality Standard)

This lab demonstrates the expected directory layout per `refs/assignment-quality.md`:

```
labs/lab-01-name-registry/
├── README.md              ← this file
├── starter/
│   ├── src/
│   │   └── main.rs        ← editable: scaffold with TODOs
│   ├── tests/
│   │   └── registry_test.rs  ← frozen: test suite
│   ├── provided/
│   │   └── (none for this lab)
│   ├── run.sh             ← frozen: runs `cargo run`
│   ├── test.sh            ← frozen: runs `cargo test`
│   └── Cargo.toml         ← frozen: project manifest
├── reviews/               ← generated only when requested
└── solution/              ← generated only when requested
```

### starter/src/main.rs (scaffold)

```rust
struct Registry {
    // TODO: Define the internal storage field.
    // Why: This practices choosing owned vs borrowed storage — Ch 03.
    // Hint: We need to store multiple owned Strings. Which collection from Ch 06 works?
    // Constraint: Field must be private.
}

impl Registry {
    fn new() -> Self {
        // TODO: Return an empty Registry.
        // Why: Practices struct initialization — Ch 05.
        todo!()
    }

    fn add(&mut self, name: String) {
        // TODO: Store the name in the registry.
        // Why: Practices ownership transfer (String moved into the struct) — Ch 03.
        // Hint: What method on Vec pushes a value?
        // Constraint: Must take ownership of the String, not borrow it.
        todo!()
    }

    fn contains(&self, name: &str) -> bool {
        // TODO: Return true if the name is in the registry.
        // Why: Practices borrowing for read-only access — Ch 04.
        // Hint: `&str` and `String` can be compared with ==.
        // Constraint: Must not modify self or clone any data.
        todo!()
    }

    fn all_names(&self) -> &[String] {
        // TODO: Return a borrowed slice of all stored names.
        // Why: Practices returning borrowed data without ownership transfer — Ch 04.
        // Hint: Vec<T> can be converted to &[T] easily.
        // Constraint: Must not allocate or clone.
        todo!()
    }
}

fn main() {
    let mut reg = Registry::new();
    reg.add(String::from("Alice"));
    reg.add(String::from("Bob"));
    reg.add(String::from("Carol"));

    println!("Contains Alice? {}", reg.contains("Alice"));
    println!("Contains Dave? {}", reg.contains("Dave"));
    println!("All names: {:?}", reg.all_names());
}
```

### starter/tests/registry_test.rs

```rust
// Frozen — do not modify.

#[test]
fn test_add_and_contains() {
    let mut reg = Registry::new();
    reg.add(String::from("Alice"));
    assert!(reg.contains("Alice"));
    assert!(!reg.contains("Bob"));
}

#[test]
fn test_all_names_returns_slice() {
    let mut reg = Registry::new();
    reg.add(String::from("Alice"));
    reg.add(String::from("Bob"));
    let names = reg.all_names();
    assert_eq!(names.len(), 2);
    assert_eq!(names[0], "Alice");
    assert_eq!(names[1], "Bob");
}

#[test]
fn test_empty_registry() {
    let reg = Registry::new();
    assert!(!reg.contains("anyone"));
    assert_eq!(reg.all_names().len(), 0);
}

#[test]
fn test_ownership_transfer() {
    let mut reg = Registry::new();
    let name = String::from("Alice");
    reg.add(name);
    // After add, `name` should be moved — this line should NOT compile
    // if uncommented:
    // println!("{}", name);  // uncomment to verify move
    assert!(reg.contains("Alice"));
}

// use crate::Registry;  // (actual import path depends on Cargo.toml setup)
```

### starter/Cargo.toml

```toml
[package]
name = "lab-01-name-registry"
version = "0.1.0"
edition = "2021"

[[bin]]
name = "lab-01-name-registry"
path = "src/main.rs"

[lib]
name = "registry"
path = "src/main.rs"
```

### starter/run.sh

```bash
#!/bin/bash
# Frozen — do not modify.
cargo run
```

### starter/test.sh

```bash
#!/bin/bash
# Frozen — do not modify.
cargo test
```
