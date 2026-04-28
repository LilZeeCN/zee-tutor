# Lab 1: The Name Registry

> Chapters: [[chapters/03-ownership]], [[chapters/04-borrowing-and-references]]
> Difficulty: beginner
> Estimated time: 30-45 min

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
