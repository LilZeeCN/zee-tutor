# Rust Fundamentals — Syllabus

- Subject: Rust programming language
- Goal: engineering
- Level: beginner (assumes prior programming experience in another language)
- Language: English
- Total chapters: 12
- Started: 2026-04-20

---

## Chapter Roadmap

### Ch 01: Variables and Types
**Description:** How Rust declares variables, basic types, and the key concept of immutability-by-default.
**Key concepts:** `let`, `let mut`, shadowing, `i32`/`i64`/`u32`/`f64`/`bool`/`char`, `String` vs `&str` (preview only), type inference, `const`

### Ch 02: Functions and Control Flow
**Description:** Defining functions, if/else, loops, and how scope works in Rust.
**Key concepts:** `fn`, parameters, return values, `if`/`else if`/`else`, `loop`, `while`, `for..in`, expressions vs statements, block expressions, `break` with value

### Ch 03: Ownership
**Description:** Rust's core memory management model — the move, the drop, and the Copy trait.
**Key concepts:** ownership, move semantics, `drop`, `Copy` trait, stack vs heap, `Clone` trait, ownership transfer in function calls

### Ch 04: Borrowing and References
**Description:** Accessing data without taking ownership — immutable and mutable references, and the borrow checker's rules.
**Key concepts:** `&T`, `&mut T`, borrow rules (one mutable OR many immutable), dangling reference prevention, `&str` as borrowed string, reference scopes

### Ch 05: Structs and Enums
**Description:** Defining custom types with structs and enums, implementing methods, and the `Option` enum.
**Key concepts:** `struct`, named fields, tuple structs, `impl` blocks, `&self`/`&mut self`, `enum`, variants with data, `Option<T>`, `match` basics

### Ch 06: Collections
**Description:** Vectors, HashMaps, and strings — the workhorse data structures.
**Key concepts:** `Vec<T>`, `push`/`pop`/`iter`/`get`, `HashMap<K, V>`, `insert`/`entry`/`get`, `String` methods, `split`/`trim`/`parse`, iterators (preview)

### Ch 07: Error Handling
**Description:** `Result`, `?` operator, and designing functions that communicate errors clearly.
**Key concepts:** `Result<T, E>`, `Ok`/`Err`, `?` operator, `unwrap`/`expect` (and when not to use them), custom error types, `From` trait (preview), propagating errors

### Ch 08: Pattern Matching
**Description:** Full `match` power, `if let`, destructuring, and guards.
**Key concepts:** `match` arms, destructuring structs/enums/tuples, `if let`, `while let`, pattern guards, `_` wildcard, `@` bindings, refutability

### Ch 09: Traits and Generics
**Description:** Abstracting behavior with traits, writing generic functions and types, and trait bounds.
**Key concepts:** `trait`, `impl Trait for Type`, default methods, generics `<T>`, trait bounds `T: Display`, `where` clauses, `From`/`Into`, `ToString`

### Ch 10: Lifetimes
**Description:** Why references need lifetimes, how to annotate them, and the rules that let you omit them.
**Key concepts:** lifetime syntax `'a`, lifetime annotations on functions/structs, lifetime elision rules, `&'a str`, lifetime bounds, static lifetime

### Ch 11: Modules and Project Structure
**Description:** Organizing code across files, visibility rules, and Cargo workspace basics.
**Key concepts:** `mod`, `pub`, `use`, `super`/`crate`/`self`, file-based modules, `mod.rs`, `cargo`, `Cargo.toml` dependencies

### Ch 12: Testing and Documentation
**Description:** Writing tests, understanding test output, and documenting public APIs.
**Key concepts:** `#[test]`, `assert!`/`assert_eq!`/`assert_ne!`, `#[should_panic]`, unit vs integration tests, `cargo test`, `///` doc comments, `cargo doc`

---

## Practice Schedule

### Labs
| Lab | Title | After Ch | Target Chapters | Difficulty |
|-----|-------|----------|-----------------|------------|
| 1 | Name Registry | Ch 04 | Ch 03, Ch 04 | beginner |
| 2 | Todo List CLI | Ch 06 | Ch 05, Ch 06 | beginner |
| 3 | Config Parser | Ch 08 | Ch 07, Ch 08 | intermediate |
| 4 | Generic Stack | Ch 09 | Ch 09 | intermediate |
| 5 | Mini HTTP Router | Ch 10 | Ch 09, Ch 10 | intermediate |

### Projects
| Project | Title | After Ch | Target Chapters | Difficulty |
|---------|-------|----------|-----------------|------------|
| 1 | Mini Key-Value Store | Ch 07 | Ch 01-07 | intermediate |
| 2 | Markdown Parser | Ch 10 | Ch 06-10 | advanced |
| 3 | Task Runner CLI | Ch 12 | Ch 08-12 | advanced |
