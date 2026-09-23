# 03. Ownership — Rust's Core Design

> Prerequisites: [[chapters/01-variables-and-types]], [[chapters/02-functions-and-control-flow]]
> Estimated time: 45 min

## Every Language Has to Answer One Question

Here's a C program that looks perfectly reasonable:

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

char *greeting(void) {
    char *msg = malloc(64);
    if (msg == NULL) { exit(EXIT_FAILURE); }
    strcpy(msg, "Hello, world!");
    return msg;
}

int main(void) {
    char *a = greeting();
    char *b = a;          // now both a and b point to the same memory
    free(a);
    printf("%s\n", b);    // use-after-free — undefined behavior
    free(b);              // double free — also undefined behavior
    return 0;
}
```

This is a deliberately invalid C example: it reads freed memory and calls `free` twice on the same allocation. Its behavior is undefined. No particular printed text, warning, or crash is guaranteed; an AddressSanitizer build can help diagnose the invalid access. The example illustrates why ownership of a shared allocation must be managed consistently.

Languages organize memory management differently: C provides explicit allocation and deallocation; Java and Python provide automatic memory management. Rust uses **ownership rules checked by the compiler** to reject invalid moves in safe code. These checks do not require a tracing garbage collector. Allocation and destruction still take work at runtime, and ownership does not prevent every program failure.

## Let's Watch It Break in Rust

Start with something totally natural: create a string, assign it to a second variable, use both. In languages with shared object references, both names can remain usable.

One vocabulary item first: `String::from("hello")` builds a **String** — growable text that lives on the heap. The heap part is what this chapter is about.

```rust
fn main() {
    let s1 = String::from("hello");
    let s2 = s1;
    println!("{s1}");  // what happens here?
    println!("{s2}");
}
```

Coming from Python, JavaScript, or Java, you'd expect "hello" twice. In Rust, it doesn't compile:

```text
error[E0382]: borrow of moved value: `s1`
 --> src/main.rs:4:16
  |
2 |     let s1 = String::from("hello");
  |         -- move occurs because `s1` has type `String`
3 |     let s2 = s1;
  |              -- value moved here
4 |     println!("{s1}");
  |                ^^ value borrowed here after move
```

The compiler says `s1` was **moved** into `s2`, and `s1` is now dead. But we didn't call any "move" function — that's a plain assignment. Why would Rust reject something this basic? To see the reason, look at what a `String` actually is in memory.

## What a String Looks Like in Memory

A `String` has two parts.

**The local value**, drawn on the stack in this teaching model: a pointer to the heap data, a length, and a capacity. A common 64-bit representation occupies 24 bytes; exact placement and generated copies are implementation details, not the ownership rule.

**On the heap**: the actual UTF-8 bytes.

```text
Stack                          Heap
┌──────────────────┐          ┌───┬───┬───┬───┬───┐
│ s1               │          │ h │ e │ l │ l │ o │
│  ptr: ───────────┼────────→ └───┴───┴───┴───┴───┘
│  len: 5          │
│  cap: 5          │
└──────────────────┘
```

Now, when we write `let s2 = s1`, what *should* the language do with those two parts? Compare three possible assignment designs for this example.

**Option A: copy the stack part, share the heap.** Both variables end up pointing at the same bytes:

```text
Stack                          Heap
┌──────────────────┐          ┌───┬───┬───┬───┬───┐
│ s1               │     ┌──→ │ h │ e │ l │ l │ o │
│  ptr: ───────────┼─────┘    └───┴───┴───┴───┴───┘
│  len: 5          │                  ↑
│  cap: 5          │                  │
└──────────────────┘                  │
┌──────────────────┐                  │
│ s2               │                  │
│  ptr: ───────────┼─────────────────┘
│  len: 5          │
│  cap: 5          │
└──────────────────┘
```

A C pointer assignment copies the pointer. Leaving that pointer's scope does not free a `malloc` allocation: the opening example fails because it explicitly calls `free` twice on the same allocation. A C++ type that owns a raw pointer also needs appropriate copy/destruction behavior; standard resource-owning types such as `std::string` already define that behavior. Do not confuse pointer aliasing with automatic ownership management.

**Option B: deep-copy everything.** Copy the stack part AND allocate fresh heap memory holding a copy of the bytes. Safe — but expensive, and *silently* expensive. If the string is 10 MB, an innocent-looking `=` just became a hidden O(n) operation you can't see in the code.

**Option C: move.** Transfer the header to `s2`, then **invalidate `s1`**. The heap buffer is not duplicated. One binding owns this allocation, so the two bindings cannot both drop it in safe Rust. The compiler may optimize away the header copy itself:

```text
Stack                          Heap
┌──────────────────┐          ┌───┬───┬───┬───┬───┐
│ s1: [INVALID]    │          │ h │ e │ l │ l │ o │
│                  │          └───┴───┴───┴───┴───┘
└──────────────────┘                  ↑
┌──────────────────┐                  │
│ s2               │                  │
│  ptr: ───────────┼─────────────────┘
│  len: 5          │
│  cap: 5          │
└──────────────────┘
```

When `s2` goes out of scope, the heap memory is freed exactly once. This move prevents the duplicate ownership error illustrated above in safe Rust. Unsafe code and foreign interfaces need their own correctness checks.

This hands you the most useful habit for the rest of the course: **when Rust rejects your code, ask "what bug is it preventing?" — not "how do I make this compile?"** E0382 identifies a use after a move. The old binding is unavailable even if the allocation remains alive under its new owner; it does not prove that an actual use-after-free would have occurred in every rejected program.

## The Three Rules

Now that you've seen *why*, the rules themselves are short:

1. **Every value has an owner** — for the local `String` examples here, this is the binding that currently owns it. Owners can also be fields or collections, which later chapters cover.
2. **When the owner goes out of scope, the value is normally dropped.** For a `String`, dropping releases its heap allocation. Explicit moves, early drops, and advanced ownership patterns need their own trace.
3. **Ownership can be transferred (moved) — and then the old owner is invalid.**

All three in seven lines:

```rust
fn main() {
    let s1 = String::from("hello");  // s1 owns "hello"
    let s2 = s1;                     // ownership moves to s2; s1 is invalid

    println!("{s2}");                // works — s2 is the owner
}   // s2 goes out of scope → "hello" freed. Once.
```

```text
hello
```

Breaking it down:

① `String::from("hello")` allocates heap memory and fills in the stack header. `s1` is the owner (rule 1).
② `let s2 = s1` transfers the header to `s2` and marks `s1` invalid (rule 3). The heap data doesn't budge — only the responsibility ticket changes hands.
③ `println!("{s2}")` compiles because `s2` is the current, valid owner.
④ At the closing `}`, `s2` leaves scope and Rust frees the heap memory (rule 2). `s1` was invalidated back at ②, so there is no second free.

## You Decide When the Drop Happens

For the local `String` below, leaving its scope runs its destructor. This makes scope placement a memory-management tool. Values moved out of a block are owned elsewhere; trace ownership before assuming the closing brace drops them. Two small tools for the demo: `.repeat(n)` builds a new String repeating the original n times, and `.len()` returns a String's length in bytes.

```rust
fn main() {
    println!("[1] start");
    {
        let big = String::from("x").repeat(10_000_000);  // 10 MB allocated
        println!("[2] holding {} bytes", big.len());
    }   // big's owner leaves scope → the 10 MB is freed right here
    println!("[3] the 10 MB is already gone");
}
```

```text
[1] start
[2] holding 10000000 bytes
[3] the 10 MB is already gone
```

In this Rust example, normal block exit releases the allocation to the allocator. The allocator may retain that memory for reuse, so the process's reported memory need not immediately shrink. When you're holding something big — a parsed file, a decoded image — wrapping it in a block that ends as soon as you've extracted what you need is a legitimate, idiomatic way to bound peak memory.

## Why Don't Integers Move?

Here's a wrinkle. This compiles, and both variables stay usable:

```rust
fn main() {
    let x = 42;
    let y = x;            // x is copied, not moved
    println!("{x} {y}");
}
```

```text
42 42
```

Same `let b = a;` syntax as the String example, opposite behavior. What's different? Look at what the type *stores*. An `i32` is a 4-byte integer value — no pointer, no heap data, nothing that could be double-freed. The whole "who frees the heap memory?" question doesn't apply. Small integer copies are generally inexpensive; the generated instruction count is an optimization detail. The language-level reason both bindings remain usable is that `i32` implements `Copy`.

Rust formalizes this with the **`Copy` trait**. A type that implements `Copy` is duplicated on assignment instead of moved. The list is short and predictable: integers, floats, `bool`, `char`, and tuples/arrays made only of `Copy` types. Use the type contract: **a `Copy` type is copied; a non-`Copy` value is moved.** Storage location is not the rule. A type may live on the stack without implementing `Copy`, and some references are `Copy` even though they point elsewhere. Those types appear in later chapters.

**Quick check:** `let a = true; let b = a;` — is `a` still usable afterward? Work it out from the rule of thumb before running it. (`bool` implements `Copy`, so yes.)

## Why Not Make Everything Copy?

If copying solves the problem for integers, why not deep-copy Strings on assignment too and skip the whole move business? Because copying isn't always cheap — and Rust refuses to hide expensive work behind innocent syntax.

You met `.repeat(n)` and `.len()` in the scope section — here they make the cost difference between a move and a copy impossible to miss.

```rust
fn main() {
    let big = String::from("x").repeat(10_000_000);  // a 10 MB String
    let moved = big;             // transfers ownership; big is now invalid
    let copied = moved.clone();  // allocates a fresh 10 MB, copies every byte
    println!("{} {}", moved.len(), copied.len());
}
```

```text
10000000 10000000
```

For this `String`, a move transfers the small header without duplicating the 10 MB buffer; the compiler may optimize away the header copy itself. **`.clone()`** on this nonempty `String` creates a separate buffer and copies the text. This distinguishes these two operations, but it is not a universal allocation detector: `format!`, `to_owned`, collection growth, and other operations can allocate without `.clone()`, while cloning some other types is cheap.

## Functions Take Ownership Too

A function parameter is a binding, just like `let param = argument;`. So passing a value follows the same move rules:

```rust
fn greet(name: String) {
    println!("Hello, {name}!");
}

fn main() {
    let user = String::from("Alice");
    greet(user);
    println!("Goodbye, {user}!");  // ← won't compile
}
```

```text
error[E0382]: borrow of moved value: `user`
 --> src/main.rs:8:28
  |
6 |     let user = String::from("Alice");
  |         ---- move occurs because `user` has type `String`
7 |     greet(user);
  |           ---- value moved here
8 |     println!("Goodbye, {user}!");
  |                          ^^^^ value borrowed here after move
```

Trace what happened:

① `user` owns the String.
② `greet(user)` moves ownership into the parameter `name`. `user` is invalid from this line on.
③ Inside `greet`, `name` is the owner; printing works.
④ When `greet` returns, `name` goes out of scope and the String is dropped — freed, gone.
⑤ Back in `main`, the last line tries to use `user`, invalidated at ②. Rejected.

Note what ④ means: the String wasn't just inaccessible after the call — it was *destroyed* when the function returned. If `main` still needs the value, one workaround is to pass ownership back out. Returning a value moves it to the caller — the existing text buffer changes owner without being duplicated:

```rust
fn greet(name: String) -> String {
    println!("Hello, {name}!");
    name  // move ownership back to the caller
}

fn main() {
    let user = String::from("Alice");
    let user = greet(user);        // move in, move back out
    println!("Goodbye, {user}!");
}
```

```text
Hello, Alice!
Goodbye, Alice!
```

It works. But scale it up and the pain is obvious:

```rust
fn shout_all(a: String, b: String, c: String) -> (String, String, String) {
    println!("{a}! {b}! {c}!");
    (a, b, c)  // hand all three back
}

fn main() {
    let (a, b, c) = shout_all(
        String::from("one"),
        String::from("two"),
        String::from("three"),
    );
    println!("still here: {a} {b} {c}");
}
```

```text
one! two! three!
still here: one two three
```

Every function shuttles every value in and back out like a baggage carousel. This is exactly the problem **borrowing** solves — in [[chapters/04-borrowing-and-references]] you'll see how `&` lets a function *use* a value without *taking* it, and most of this ceremony disappears.

## Engineering Decisions: Move, Clone, or Hand It Back?

Until borrowing arrives next chapter, you have three tools — move, `.clone()`, and return-it-back — and choosing between them is a design decision, not a fight with the compiler. Here's a scenario you'll actually meet: a signup flow where the username has two destinations.

```rust
fn store_user(username: String) {
    // stand-in for a real database insert
    println!("[db] inserted user: {username}");
}   // username dropped here — the database was its last stop

fn send_welcome_email(username: String) {
    println!("[email] to {username}: your account is ready");
}   // this copy dropped here

fn main() {
    let name = String::from("alice");

    send_welcome_email(name.clone()); // name is needed again below → give a clone
    store_user(name);                 // last use → move it, clone nothing

    println!("[app] signup finished");
}
```

```text
[email] to alice: your account is ready
[db] inserted user: alice
[app] signup finished
```

The ownership flow, traced:

```text
main
  name ── owned by main
   ├─ name.clone() ──→ send_welcome_email   (owns the clone; drops it on return)
   └─ name ─────────→ store_user            (owns the original; drops it on return)
```

The reasoning: `store_user` is the **last consumer** of the name, so it takes the original by move, without duplicating its text. `send_welcome_email` runs while `name` is still needed later, so it gets an explicit `.clone()` — one visible allocation, chosen on purpose, with a comment saying why. That's the pattern in one sentence: **the last user takes the value; earlier users get a deliberate clone** (until Chapter 4 gives you borrowing for the read-only cases).

When to use which:

| You want to… | Reach for | When NOT to use it |
|---|---|---|
| hand the value to its final destination | a move | the caller still needs the value afterward |
| give two places their own independent copy | `.clone()` | the second place only *reads* — that's borrowing's job (Ch 04); borrowing may avoid an unnecessary text copy |
| let a function use the value and keep it yourself | return ownership back | more than 1-2 values — the carousel gets absurd; wait for `&` in Ch 04 |

And from the function author's side — should your function take `String` by value?

| Your function… | Take ownership? | Why |
|---|---|---|
| keeps the value after returning (stores it, sends it onward) | Often | owned storage needs an owned value; accepting a move can avoid copying borrowed input |
| is the last step in the value's life | Yes | the caller loses it — and that's the point |
| only reads or formats the value | No | don't force every caller to clone just so you can look; use `&` once you have Ch 04 |

**Quick check:** swap the two calls in `main` — `store_user(name)` first, then `send_welcome_email(name.clone())`. Predict the compiler error before you run it. (Hint: after the move on the first line, what does `.clone()` have left to clone?)

## Common Mistakes and Coding Traps

Conceptual misconceptions:

- **"A move always copies the same number of bytes."** — No. For the `String` examples it transfers the header without duplicating the heap buffer; other types and compiler optimizations differ. Track ownership first.
- **"Just `.clone()` everything until the errors stop."** — A nonempty `String` clone duplicates its text; other types have different clone costs. Ask who needs ownership, then choose a move, a justified clone, or borrowing (Ch 04).
- **"Ownership is Rust's word for reference counting."** — No. Ownership rules are checked statically; `Rc<T>` is a later, separate mechanism with runtime reference counts. Destruction and allocation still have runtime work.
- **"Returning an owned `String` must copy its text."** — Returning transfers ownership of that buffer; it does not require a duplicate text allocation.
- **"The String in this scope waits for a garbage collector."** — In these examples, its owner leaving scope drops it. Later topics include explicit early drop, shared ownership, and intentional leaks; do not generalize beyond the shown ownership path.

Coding traps:

| What you wrote | What you'll see | How to get out |
|---|---|---|
| Used a variable after passing it to a function | `error[E0382]: borrow of moved value` | Reorder so the move is the last use, hand ownership back, or borrow (Ch 04) |
| `.clone()` inside a hot loop to silence E0382 | Compiles; repeated nonempty String copies may add allocation and CPU costs | Hoist the clone out of the loop, or restructure so the loop doesn't need ownership |
| `.clone()` at every call site "to be safe" | Works in the demo; allocation-heavy in production | Clone only when two owners are genuinely needed; default to moving |
| Assumed `let s2 = s1;` copies the String | Baffling "moved value" errors three lines later | Check the type: `String` moves; types implementing `Copy` copy |

## Quick Reference

What `let b = a;` does, by type — for review:

| Type of `a` | What happens | `a` afterwards | Cost |
|---|---|---|---|
| `i32`, `f64`, `bool`, `char` | copy | still valid | generally cheap; instruction count varies |
| `String` | move | invalid | transfers its header; no text duplication |
| `String` via `a.clone()` | deep copy | still valid | for nonempty text: new buffer + byte copy |

## Key Takeaways

1. Trace who owns a value; the local owned `String` is normally dropped when its owner leaves scope.
2. Moving a `String` transfers ownership of its existing allocation and makes the old binding unusable.
3. Integers, floats, `bool`, and `char` implement `Copy`; the trait, not storage location, determines copying.
4. Passing a non-`Copy` value by value moves ownership in. In our `greet` example it is dropped on return unless handed back; other functions may store it or move it onward.
5. A nonempty `String` clone copies its text; other operations can allocate too, and clone costs depend on type.
6. Design rule of thumb: the last user of a value takes it by move; earlier users get a deliberate, visible clone (or, from Chapter 4, a borrow).
7. E0382 means a moved binding was reused; trace the move and decide whether to return, borrow, or explicitly copy the value.

## What's Next

- **Ready for:** [[chapters/04-borrowing-and-references]] — use a value without taking it; this deletes most of the clones and all of the hand-it-back ceremony from this chapter
- **Related:** [[chapters/02-functions-and-control-flow]] — scope boundaries are where drops happen; revisit it if the ①-④ traces feel shaky
- **Practice:** Lab 02: Ownership in Practice — say "generate lab" when ready

## Sources and Checks

- [The Rust Book, Ownership](https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html): moves, copying, and automatic dropping.
- [Rust standard library, String representation](https://doc.rust-lang.org/std/string/struct.String.html#representation): pointer, length, capacity, and buffer ownership.
- [GNU C Library, Freeing Memory Allocated with malloc](https://sourceware.org/glibc/manual/2.44/html_node/Freeing-after-Malloc.html): explicit deallocation.
- Diagnostic text is illustrative and may vary by compiler version; the C opening intentionally has no promised runtime output.
