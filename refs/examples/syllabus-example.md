# Rust Fundamentals — Syllabus

- Subject: Rust programming language
- Goal: engineering
- Level: beginner (assumes prior programming experience in another language)
- Language: English
- Total chapters: 12
- Started: 2026-04-18

---

## Learning Outcomes

### Enduring Understandings
1. Ownership is a general model for reasoning about resources — one accountable owner per resource — that applies beyond Rust to files, locks, and connections.
2. A strong type system is a design tool: encoding invariants in types moves whole classes of bugs from runtime to compile time.
3. Compiler errors are a design dialogue — the borrow checker rejects programs that are ambiguous about responsibility, and idiomatic Rust makes responsibility explicit.

### Essential Questions
1. When should a rule be enforced by the compiler, and when should it be left to programmer discipline?
2. Who is responsible for this piece of data right now — and how does the code make that visible?
3. What does it cost to make a program "safe", and when is that cost worth paying?

### Terminal Skills
1. Design and implement a multi-module Rust CLI application that compiles cleanly and passes its test suite.
2. Debug borrow-checker and lifetime errors by reading compiler diagnostics and applying idiomatic fixes.
3. Model a problem domain with structs, enums, and traits so that invalid states fail to compile.

---

## Chapter Roadmap

### Ch 01: Variables and Types
**Description:** How Rust declares variables, basic types, and the key concept of immutability-by-default.
**Key concepts:** `let`, `let mut`, shadowing, `i32`/`i64`/`u32`/`f64`/`bool`/`char`, `String` vs `&str` (preview only), type inference, `const`, `println!`/`format!` for output and string building
**Know:**
- `let` bindings are immutable by default; `let mut` opts into mutability.
- `println!` prints a formatted line; `format!` builds a new `String` from the same `{}` placeholder syntax.
- Shadowing rebinds a name with a new `let` and may change its type; `mut` reassignment may not.
- `const` requires an explicit type annotation and a compile-time constant value.
**Understand:**
- Immutability-by-default turns "does anything change this value?" from a whole-program search into a local, compiler-checked fact.
**Do:**
- Declare and initialize variables of the primitive types with and without type inference.
- Refactor a `mut`-heavy snippet into shadowed immutable bindings.

### Ch 02: Functions and Control Flow
**Description:** Defining functions, if/else, loops, and how scope works in Rust.
**Key concepts:** `fn`, parameters, return values, `if`/`else if`/`else`, `loop`, `while`, `for..in`, expressions vs statements, block expressions, `break` with value
**Know:**
- A block's final expression without a semicolon is its value; adding `;` turns it into a statement.
- `fn` signatures require explicit parameter and return types — no inference at function boundaries.
- `loop` can return a value via `break value;`; `while` and `for` cannot.
**Understand:**
- Rust is expression-oriented: `if` and blocks produce values, which replaces many temporary mutable variables.
**Do:**
- Write functions with typed parameters and return values, using expression returns where idiomatic.
- Rewrite index-based iteration as `for..in` loops over ranges.

### Ch 03: Ownership
**Description:** Rust's core memory management model — the move, the drop, and the Copy trait.
**Key concepts:** ownership, move semantics, `drop`, `Copy` trait, stack vs heap, `Clone` trait, ownership transfer in function calls
**Know:**
- The three ownership rules: every value has one owner; ownership can move; the value is dropped when its owner leaves scope.
- `Copy` types (integers, floats, `bool`, `char`) are duplicated on assignment; non-`Copy` types like `String` are moved.
- Passing a non-`Copy` value to a function moves it, invalidating the caller's binding.
**Understand:**
- Rust moves instead of copying so that exactly one owner frees each heap allocation — ruling out double-free at compile time.
**Do:**
- Predict compile-or-fail for code that assigns, passes, and returns owned values.
- Fix "value moved here" errors by restructuring ownership (returning values, cloning deliberately, or reordering use).

### Ch 04: Borrowing and References
**Description:** Accessing data without taking ownership — immutable and mutable references, and the borrow checker's rules.
**Key concepts:** `&T`, `&mut T`, borrow rules (one mutable OR many immutable), dangling reference prevention, `&str` as borrowed string, reference scopes
**Know:**
- At any time a value may have many `&T` references or exactly one `&mut T` — never both.
- A reference's scope ends at its last use, not at the closing brace.
- `&str` is a borrowed string slice; `&String` coerces to `&str` at call sites.
**Understand:**
- The borrow rules are compile-time reader-writer locking: shared readers or one exclusive writer, never both.
**Do:**
- Rewrite ownership-transferring APIs to borrow instead (`fn len(s: &str)` over `fn len(s: String)`).
- Diagnose and fix "cannot borrow as mutable" errors by shortening reference scopes.

### Ch 05: Structs and Enums
**Description:** Defining custom types with structs and enums, implementing methods, and the `Option` enum.
**Key concepts:** `struct`, named fields, tuple structs, `impl` blocks, `&self`/`&mut self`, `enum`, variants with data, `Option<T>`, `match` basics
**Know:**
- `impl` blocks hold methods; `&self`, `&mut self`, and `self` receivers borrow, mutably borrow, or consume the instance.
- `enum` variants can carry data of different shapes.
- Rust has no null; absence of a value is expressed as `Option<T>` = `Some(T)` or `None`.
**Understand:**
- Enums make invalid states unrepresentable: the compiler forces every variant to be handled, so forgotten cases become compile errors.
**Do:**
- Model a small domain with structs and enums and implement methods with correct receiver types.
- Replace sentinel values (`-1`, `""`) with `Option<T>` and handle both variants with `match`.

### Ch 06: Collections
**Description:** Vectors, HashMaps, and strings — the workhorse data structures.
**Key concepts:** `Vec<T>`, `push`/`pop`/`iter`/`get`, `HashMap<K, V>`, `insert`/`entry`/`get`, `String` methods, `split`/`trim`/`parse`, iterators (preview)
**Know:**
- Indexing a `Vec` out of bounds panics; `get` returns `Option` instead.
- `entry(key).or_insert(default)` reads-or-initializes a `HashMap` slot in one call.
- `String` is UTF-8 and cannot be indexed by integer position.
**Understand:**
- Choosing a collection is choosing an access pattern: `Vec` for ordered traversal, `HashMap` for keyed lookup.
**Do:**
- Build a word-count program using the `HashMap` entry API.
- Parse a line of text into typed values with `split`, `trim`, and `parse`.

### Ch 07: Error Handling
**Description:** `Result`, `?` operator, and designing functions that communicate errors clearly.
**Key concepts:** `Result<T, E>`, `Ok`/`Err`, `?` operator, `unwrap`/`expect` (and when not to use them), custom error types, `From` trait (preview), propagating errors
**Know:**
- `?` returns the `Err` early to the caller and requires a compatible function return type.
- `unwrap`/`expect` panic on `Err` — acceptable in tests and prototypes, not in library code.
- `parse::<T>()` returns a `Result`, not a value.
**Understand:**
- Encoding failure in return types forces callers to decide at the call site — errors become values, not control-flow surprises.
**Do:**
- Refactor panicking code into `Result`-returning functions chained with `?`.
- Define a custom error enum and return it from a fallible parser.

### Ch 08: Pattern Matching
**Description:** Full `match` power, `if let`, destructuring, and guards.
**Key concepts:** `match` arms, destructuring structs/enums/tuples, `if let`, `while let`, pattern guards, `_` wildcard, `@` bindings, refutability
**Know:**
- `match` must be exhaustive; `_` catches all remaining cases.
- Patterns destructure structs, enums, and tuples directly in arms and `let` bindings.
- `if let` handles a single pattern; `while let` loops while a pattern matches.
**Understand:**
- Exhaustiveness turns "did I handle every case?" into a compile error, so adding an enum variant finds every affected `match` for you.
**Do:**
- Replace nested if-else chains with `match` using destructuring and guards.
- Choose between `match` and `if let` based on how many cases matter.

### Ch 09: Traits and Generics
**Description:** Abstracting behavior with traits, writing generic functions and types, and trait bounds.
**Key concepts:** `trait`, `impl Trait for Type`, default methods, generics `<T>`, trait bounds `T: Display`, `where` clauses, `From`/`Into`, `ToString`
**Know:**
- A generic function can only call methods its trait bounds guarantee.
- `impl Trait for Type` implements a trait; default methods can be overridden.
- Implementing `From` gives you `Into` for free.
**Understand:**
- Traits invert dependencies: functions depend on capabilities, not on concrete types.
**Do:**
- Write generic functions with minimal trait bounds using `where` clauses.
- Implement `Display` and `From` for a custom type.

### Ch 10: Lifetimes
**Description:** Why references need lifetimes, how to annotate them, and the rules that let you omit them.
**Key concepts:** lifetime syntax `'a`, lifetime annotations on functions/structs, lifetime elision rules, `&'a str`, lifetime bounds, static lifetime
**Know:**
- Lifetime parameters name relationships between reference lifetimes; they describe, never extend.
- The three elision rules and when they make annotations unnecessary.
- Structs holding references require lifetime annotations.
**Understand:**
- Lifetimes make "how long is this borrow valid?" part of a function's public contract instead of a hidden runtime property.
**Do:**
- Annotate functions returning references and explain why elision fails for them.
- Fix "borrowed value does not live long enough" by restructuring scopes or returning owned data.

### Ch 11: Modules and Project Structure
**Description:** Organizing code across files, visibility rules, and Cargo workspace basics.
**Key concepts:** `mod`, `pub`, `use`, `super`/`crate`/`self`, file-based modules, `mod.rs`, `cargo`, `Cargo.toml` dependencies
**Know:**
- Items are private by default; `pub` exposes them one level at a time.
- `mod` declarations map to files and directories; `crate`/`super`/`self` anchor paths.
- `main.rs` and `lib.rs` are separate crate roots in the same package.
**Understand:**
- Privacy-by-default makes a module's public surface a deliberate API decision rather than an accident.
**Do:**
- Split a single-file program into modules across files with a minimal `pub` surface.
- Add an external crate via `Cargo.toml` and use it.

### Ch 12: Testing and Documentation
**Description:** Writing tests, understanding test output, and documenting public APIs.
**Key concepts:** `#[test]`, `assert!`/`assert_eq!`/`assert_ne!`, `#[should_panic]`, unit vs integration tests, `cargo test`, `///` doc comments, `cargo doc`
**Know:**
- Unit tests live in a `#[cfg(test)] mod tests`; integration tests in `tests/` see only the public API.
- `#[should_panic]` asserts that a test panics; `cargo test` runs tests in parallel.
- `///` doc comments support runnable examples that `cargo test` executes.
**Understand:**
- Integration tests exercise the API a user sees, so they double as an honesty check on your public interface.
**Do:**
- Write unit and integration tests for a small library.
- Document a public function with a runnable doctest.

---

## Practice Schedule

### Labs
| Lab | Title | After Ch | Target Chapters | Difficulty |
|-----|-------|----------|-----------------|------------|
| 1 | Temperature Converter (warm-up) | Ch 02 | Ch 01, Ch 02 | guided |
| 2 | Ownership in Practice | Ch 03 | Ch 03 | guided |
| 3 | Name Registry | Ch 04 | Ch 03, Ch 04 | guided |
| 4 | Todo List CLI | Ch 06 | Ch 05, Ch 06 | structured |
| 5 | Config Parser | Ch 08 | Ch 07, Ch 08 | structured |
| 6 | Generic Stack | Ch 09 | Ch 09 | structured |
| 7 | Mini HTTP Router | Ch 11 | Ch 10, Ch 11 | open |
| 8 | Tested Library | Ch 12 | Ch 11, Ch 12 | open |

### Projects
| Project | Title | After Ch | Target Chapters | Difficulty |
|---------|-------|----------|-----------------|------------|
| 1 | Mini Key-Value Store (minidb) | Ch 08 | Ch 05-08 | structured |
| 2 | Markdown Parser | Ch 12 | Ch 09-12 | open |

### Interleaved Reviews
| Review | After Ch | Source Chapters | Exercise Types |
|--------|----------|-----------------|----------------|
| 1 | Ch 03 | Ch 01-03 | discrimination, free-recall |
| 2 | Ch 06 | Ch 04-06 | error-correction, brain-dump |
| 3 | Ch 09 | Ch 07-09 | discrimination, error-correction |
| 4 | Ch 12 | Ch 10-12 | brain-dump, free-recall |

### Assessment Alignment
| Ch | Core Concept | Planned Assessments |
|----|-------------|---------------------|
| 01 | immutability, shadowing, basic types | Ch 01 quiz, Lab 1 |
| 02 | functions, expressions vs statements, loops | Ch 02 quiz, Lab 1 |
| 03 | move semantics, Copy trait, drop | Ch 03 quiz, Lab 2, Lab 3 |
| 04 | borrow rules, reference scopes | Ch 04 quiz, Lab 3 |
| 05 | structs, enums, Option | Ch 05 quiz, Lab 4, Project 1 |
| 06 | Vec, HashMap, string parsing | Ch 06 quiz, Lab 4, Project 1 |
| 07 | Result, ? operator, custom errors | Ch 07 quiz, Lab 5, Project 1 |
| 08 | match exhaustiveness, destructuring | Ch 08 quiz, Lab 5, Project 1 |
| 09 | traits, generics, trait bounds | Ch 09 quiz, Lab 6, Project 2 |
| 10 | lifetime annotations, elision | Ch 10 quiz, Lab 7, Project 2 |
| 11 | modules, visibility, Cargo | Ch 11 quiz, Lab 7, Project 2 |
| 12 | unit/integration tests, doctests | Ch 12 quiz, Lab 8, Project 2 |
