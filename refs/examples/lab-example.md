# Lab Example — `labs/lab-02-ownership/`

> **How to read this file:** it shows the complete generated contents of ONE lab
> directory. Each generated file appears below as a fenced block labeled with its
> path. When generating a real lab, write each block to its own file — never put
> the directory tree or the other files' contents inside the learner's README.md.

Scaffold verified: compiles out of the box, all tests fail on `todo!()` panics
until implemented, and pass with a correct implementation.

After extracting the files, make the scripts executable: `chmod +x starter/run.sh starter/test.sh`.

## Directory Layout

```
labs/lab-02-ownership/
├── README.md
├── starter/
│   ├── src/
│   │   ├── lib.rs             ← editable: functions with TODOs
│   │   └── main.rs            ← editable: pre-filled demo binary
│   ├── tests/
│   │   └── ownership_test.rs  ← frozen: test suite
│   ├── run.sh                 ← frozen: runs `cargo run`
│   ├── test.sh                ← frozen: runs `cargo test`
│   └── Cargo.toml             ← frozen: project manifest
├── reviews/                   ← generated only when requested
└── solution/                  ← generated only when requested
```

## File: `README.md`

````markdown
# Lab 2: Ownership in Practice

> Chapters: [[chapters/03-ownership]]
> Difficulty: guided
> Estimated time: 20-30 min
> Editable paths: `starter/src/`
> Frozen paths: `starter/tests/`, `starter/run.sh`, `starter/test.sh`
> Check command: `cd starter && ./test.sh`

## Objective

Implement three small functions that pass `String` values in and out of
functions. Every decision in this lab is the same decision: does this function
need to *own* its input, and who owns the result? You will move values in,
get new ones back by returning them, and practice producing two independently owned values with `.clone()`. Only Ch 01-03 concepts — no references yet;
that is the point.

## Requirements

1. `shout(message: String) -> String` — returns the message uppercased with `!` appended. Consumes its input.
2. `sign_letter(letter: String, name: String) -> String` — returns the letter, a newline, then `— ` and the name. Consumes both inputs.
3. `duplicate(word: String) -> (String, String)` — returns TWO independent owned copies of the word.
4. All tests pass: `cd starter && ./test.sh`.
5. The whole file may contain at most ONE `.clone()` call. Decide where it is genuinely needed.

## Small API Bridge

The ownership decision is the target; text formatting is provided background.
`message.to_uppercase()` returns a new uppercase `String`.
`format!("{}!", message)` builds a new `String` ending in `!`.
These helpers may allocate; do not use the absence of `.clone()` as proof of no copying.

## Hints

<details><summary>Hint 1: Where does the one clone go?</summary>

Two of the three functions can be written with zero clones — the input is moved
in, transformed, and a new value is moved out. Only one function must produce
two owned values with the same text from one input.
</details>

<details><summary>Hint 2: Building the signed letter</summary>

`format!("{}\n— {}", letter, name)` produces a new `String` from both inputs.
</details>

<details><summary>Hint 3: duplicate without fighting the compiler</summary>

Think about evaluation order: which operation needs to read the original,
and which operation consumes it? Make the independent copy before moving
away the only source you can still read.
</details>

## Stretch Goals

- `repeat_n(word: String, n: u32) -> String` — the word repeated `n` times separated by spaces. Zero clones allowed.
- Explain why moving the same `String` twice cannot create two independent owned strings. You can avoid spelling `.clone()` with other copying APIs, but that does not eliminate the need to create a second independent text buffer for nonempty input.

## Completion

When done, run `./test.sh`, then tell the tutor and share your code. It will be
reviewed for:
- Correct ownership flow: values moved in, new values moved out
- The single-clone constraint (requirement 5)
- If you attempted the stretch goal: whether your comment states the move rule correctly

A requested review includes recording its result in `progress.md` or `reviews/`; ordinary coaching remains chat-only.
````

## File: `starter/Cargo.toml`

```toml
[package]
name = "lab-02-ownership"
version = "0.1.0"
edition = "2021"
```

## File: `starter/src/lib.rs`

```rust
// Lab 2: Ownership in Practice — implement the three functions below.
// Check with ./test.sh. Placeholders use todo!() so unfinished work fails
// loudly instead of passing silently.

// Purpose: Return the message uppercased with "!" appended.
// Input: message — an owned String; this function consumes it.
// Output: a new owned String; the caller owns the result.
// Key concept: ownership transfer into and out of a function — Ch 03.
pub fn shout(message: String) -> String {
    // TODO: Uppercase the message and append "!".
    // Why: Practices taking ownership, transforming, and returning a new owned value.
    // Hint: to_uppercase() gives a new String; format! can add the "!".
    // Constraint: No .clone() in this function.
    todo!()
}

// Purpose: Append a signature line to a letter.
// Input: letter — the letter body (consumed); name — the signer (consumed).
// Output: one combined owned String: letter, newline, "— ", name.
// Key concept: a function taking ownership of MULTIPLE values — Ch 03.
pub fn sign_letter(letter: String, name: String) -> String {
    // TODO: Combine letter and name into "{letter}\n— {name}".
    // Why: Practices consuming several owned inputs to build one owned output.
    // Hint: format! accepts both values and moves neither prematurely.
    // Constraint: No .clone() in this function.
    todo!()
}

// Purpose: Produce two independent owned copies of a word.
// Input: word — an owned String; this function consumes it.
// Output: a tuple of two Strings; each is independently owned by the caller.
// Key concept: clone as a deliberate ownership decision, not a reflex — Ch 03.
pub fn duplicate(word: String) -> (String, String) {
    // TODO: Return two independent owned copies of word.
    // Why: Practices creating a second independent owned text value.
    // Hint: Order matters — see README Hint 3.
    // Constraint: Exactly one .clone() call.
    todo!()
}
```

## File: `starter/src/main.rs`

```rust
// Pre-filled demo binary — nothing to implement here.
// `cargo run` panics until lib.rs is implemented; ./test.sh is the real check.
use lab_02_ownership::{duplicate, shout, sign_letter};

fn main() {
    println!("{}", shout(String::from("hello lab")));

    let letter = String::from("Thanks for reviewing my code.");
    let name = String::from("Alice");
    println!("{}", sign_letter(letter, name));
    // `letter` and `name` were moved into sign_letter — using either
    // of them here would not compile.

    let (a, b) = duplicate(String::from("twin"));
    println!("{} / {}", a, b);
}
```

## File: `starter/tests/ownership_test.rs`

```rust
// Frozen — do not modify.
use lab_02_ownership::{duplicate, shout, sign_letter};

#[test]
fn test_shout_returns_new_owned_string() {
    assert_eq!(shout(String::from("hello")), "HELLO!");
}

#[test]
fn test_shout_handles_mixed_case() {
    assert_eq!(shout(String::from("Rust Lab")), "RUST LAB!");
}

#[test]
fn test_sign_letter_combines_both_owned_inputs() {
    let signed = sign_letter(String::from("Dear team, ship it."), String::from("Alice"));
    assert_eq!(signed, "Dear team, ship it.\n— Alice");
    // Both arguments were moved into sign_letter. Adding a use of either
    // variable after the call would not compile — that IS the lesson.
}

#[test]
fn test_duplicate_returns_two_independent_strings() {
    let (a, b) = duplicate(String::from("twin"));
    assert_eq!(a, "twin");
    assert_eq!(b, "twin");
    drop(a); // dropping one copy...
    assert_eq!(b, "twin"); // ...must not affect the other: independent owners.
}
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
