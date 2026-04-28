# 3. Ownership — Rust's Core Design

> Prerequisites: [[01-variables-and-types]], [[02-functions-and-control-flow]]
> Estimated time: 45 min

## Every Language Has to Answer One Question

Here's a C function that looks perfectly reasonable:

```c
char *greeting() {
    char *msg = malloc(64);
    strcpy(msg, "Hello, world!");
    return msg;
}

int main() {
    char *a = greeting();
    char *b = a;          // now both a and b point to the same memory
    free(a);
    printf("%s\n", b);    // 💥 use-after-free — undefined behavior
    free(b);              // 💥 double free — heap corruption
    return 0;
}
```

This compiles without warnings. It runs — sometimes. The bug shows up at 3am in production when the heap allocator happens to reuse that freed block. Millions of security vulnerabilities trace back to exactly this pattern: two pointers to the same memory, and nobody tracking who's responsible for freeing it.

Every language answers this differently. C says "you manage it, good luck." Java and Python say "garbage collector handles it — you never free anything." Rust says something new: **"We'll track ownership at compile time. The compiler knows who's responsible, and it won't let you compile code that violates the rules."**

No runtime cost. No garbage collector pauses. No 3am crashes. That's ownership.

> 🤔 **Think Stop:** Before we see Rust's approach — if you were designing a language from scratch
> and wanted to prevent double-free bugs without a garbage collector,
> what information would the compiler need to track? What rule would you enforce?

## Let's Write Some Code and Watch It Break

**Thinking:** We want to do something totally natural — create a string, assign it to another variable, and use both. This is something that works in every language we've used before. Let's try it in Rust and see what happens.

```rust
fn main() {
    let s1 = String::from("hello");
    let s2 = s1;
    println!("{s1}");  // what happens here?
    println!("{s2}");
}
```

If you come from Python, JavaScript, or Java, you'd expect this to print "hello" twice. In Rust, it doesn't compile:

```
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

The compiler says `s1` was "moved" to `s2`, and now `s1` is dead. We can't use it anymore.

Why? Why would Rust prevent something so basic? To understand, we need to see what a `String` actually looks like in memory.

> 🤔 **Think Stop:** The error says "moved." But we didn't call any move function — we just wrote `let s2 = s1`.
> Before reading on — if you were designing a language that prevents double-free bugs, and you knew two variables pointed to the same heap memory, what would you do?

## What a String Looks Like in Memory

**Thinking:** To understand why the move happens, we need to see what the compiler is actually dealing with. A `String` isn't just a bunch of characters sitting in a variable. It's a data structure that spans two areas of memory — the stack and the heap. Once we see the layout, the compiler's decision will make sense.

A `String` has two parts:

**On the stack** (the variable itself): a pointer to heap data, a length, and a capacity — 24 bytes total on a 64-bit system.

**On the heap** (the actual character data): the UTF-8 bytes.

```
Stack                          Heap
┌──────────────────┐          ┌───┬───┬───┬───┬───┐
│ s1               │          │ h │ e │ l │ l │ o │
│  ptr: ───────────┼────────→ └───┴───┴───┴───┴───┘
│  len: 5          │
│  cap: 5          │
└──────────────────┘
```

Now when we write `let s2 = s1`, what should happen? There are three options:

**Option A: Copy the stack data only.** Now both `s1` and `s2` have pointers to the same heap data:

```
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

This is what C does. And it's exactly how you get the double-free bug from our opening example. When `s2` goes out of scope, it frees the heap data. Then `s1` goes out of scope and tries to free it *again*. Heap corruption. Crash. Security vulnerability.

**Option B: Deep copy everything.** Copy the stack data AND allocate new heap memory with a copy of the bytes. Now each variable owns independent data. This is safe — but expensive. What if the string is 10MB? Every assignment becomes a hidden O(n) operation. This is what Python/Java objects do behind the scenes (with reference counting or GC), and it's exactly the runtime cost Rust wants to avoid.

**Option C: Move.** Copy the stack data to `s2`, then **invalidate `s1`**. Now there's only one owner of the heap data. No double free possible. No hidden copies. This is what Rust does.

After the move, the memory picture looks like this:

```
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

One owner. One pointer to the heap. When `s2` goes out of scope, the heap memory is freed exactly once. The C bug from our opening is structurally impossible.

> **Pattern:** Rust's "restrictions" are all compile-time prevention of memory safety bugs. When you hit a compiler error, your first question should be: "What bug is it preventing?"

## The Three Rules

Now that we've seen *why*, here are the rules:

1. **Every value has exactly one owner** — a variable that "holds" it.
2. **When the owner goes out of scope, the value is dropped** (memory freed).
3. **Ownership can be transferred (moved), but then the old owner is invalid.**

**Thinking:** Let's verify this with a concrete example. We'll create a String, move it, and then watch the drop happen. If ownership really works this way, we should be able to predict exactly when memory gets freed.

```rust
fn main() {
    let s1 = String::from("hello");  // s1 owns "hello"
    let s2 = s1;                      // ownership moves to s2; s1 is now invalid

    println!("{s2}");                  // ✅ works — s2 is the owner
}   // s2 goes out of scope → "hello" is freed. Only once. No double free.
```

① `String::from("hello")` allocates heap memory and creates the stack metadata. `s1` is the owner.
② `let s2 = s1` copies the 24 bytes of stack metadata to `s2` and marks `s1` as invalid. The heap data doesn't move — only the "ownership ticket" transfers.
③ `println!("{s2}")` works because `s2` is the current, valid owner.
④ At the closing `}`, `s2` goes out of scope. Rust calls `drop` on `s2`'s data, freeing the heap memory. Since `s1` was invalidated, there's no second free.

> 🤔 **Think Stop:** `let x = 5; let y = x;` compiles fine — both `x` and `y` are usable afterward.
> But `let s1 = String::from("hi"); let s2 = s1;` kills `s1`.
> Same syntax, different behavior. Before reading on — what's different about integers and Strings that would justify different rules?

## Why Don't Integers Move?

**Thinking:** We just said that `let s2 = s1` moves ownership. But `let y = x` with integers doesn't — both `x` and `y` stay valid. Same syntax, different semantics. This feels inconsistent, so there must be a reason. Let's think about what makes integers different from Strings.

An integer like `5` lives entirely on the stack. It's 4 bytes (or 8). There's no heap pointer, no shared data, nothing that could be double-freed. Copying those 4 bytes is essentially free — it takes a single CPU instruction.

```rust
fn main() {
    let x = 42;
    let y = x;     // x is COPIED, not moved
    println!("{x} {y}");  // ✅ both valid — prints "42 42"
}
```

Rust formalizes this with the **`Copy` trait**. Types that implement `Copy` are duplicated on assignment instead of moved. The list is short and predictable: integers, floats, booleans, `char`, and tuples/arrays containing only Copy types.

**Why not make everything Copy?** Because copying isn't always cheap. Imagine a `Vec<u8>` containing 10MB of image data. If every assignment silently copied 10MB, performance would be catastrophic. The programmer would have no idea where the bottleneck was — the hidden copies wouldn't show up in the code.

**Why not make String implement Copy?** Because a String owns heap data. If both `s1` and `s2` owned copies of the same data, you'd either need two separate heap allocations (expensive, hidden) or shared ownership with runtime bookkeeping (reference counting, garbage collection). Rust chose a third path: single ownership with zero-cost moves.

Here's a concrete way to feel the difference:

```rust
fn main() {
    let x: i32 = 42;           // 4 bytes on the stack. Copying = 1 CPU instruction.
    let y = x;                  // cheap! just copy 4 bytes.
    println!("{x} {y}");        // ✅ both valid

    let v: Vec<u8> = vec![0; 10_000_000];  // 10MB on the heap
    // If Vec implemented Copy, `let w = v;` would silently allocate
    // another 10MB and copy every byte. You wouldn't see this cost
    // anywhere in the code. That's exactly the hidden expense Rust refuses.
    let w = v;                  // move, not copy — v is invalidated
    // println!("{}", v.len()); // ❌ won't compile
    println!("{}", w.len());    // ✅ 10000000
}
```

> **Pattern:** When Rust treats two types differently, ask: "What does this type store, and what would copying it actually cost?" The Copy/Move distinction always comes down to this.

**Why not just Copy the stack part and share the heap? (What C++ does)**

C++ does this with its default copy behavior — shallow copy of the object, shared underlying data. This is the source of entire *categories* of C++ bugs: dangling pointers, double frees, iterator invalidation. Rust's move semantics are specifically designed to make this impossible. If you want a deep copy in Rust, you call `.clone()` explicitly — the cost is visible in the code.

## Functions Take Ownership Too

**Thinking:** If `let s2 = s1` moves ownership, what about passing a value to a function? The parameter binding looks a lot like `let param = argument` — so it should follow the same rules. Let's test this and see what the compiler says.

```rust
fn greet(name: String) {
    println!("Hello, {name}!");
}

fn main() {
    let user = String::from("Alice");
    greet(user);
    println!("Goodbye, {user}!");  // ❌ won't compile
}
```

① `String::from("Alice")` creates a heap-allocated string. `user` is the owner.
② `greet(user)` passes `user` to the function. This is a move — the `name` parameter now owns the String. `user` is invalidated.
③ Inside `greet`, `name` is used to print. This works fine.
④ When `greet` returns, `name` goes out of scope and the String is dropped (freed).
⑤ Back in `main`, we try to use `user` — but it was already moved into `greet`. The compiler rejects this.

The compiler error:

```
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

**Thinking:** Okay, so after calling `greet(user)`, we can't use `user` anymore. That's inconvenient. What if we need the string back? One workaround: have the function return it.

```rust
fn greet(name: String) -> String {
    println!("Hello, {name}!");
    name  // return ownership back to the caller
}

fn main() {
    let user = String::from("Alice");
    let user = greet(user);            // move in, move back out
    println!("Goodbye, {user}!");      // ✅ works now
}
```

This works, but it's awkward. Now imagine a function that takes three parameters:

```rust
fn process(a: String, b: String, c: String) -> (String, String, String) {
    println!("{a} {b} {c}");
    (a, b, c)  // return all three back — yikes
}

fn main() {
    let a = String::from("one");
    let b = String::from("two");
    let c = String::from("three");
    let (a, b, c) = process(a, b, c);
    // now we can use a, b, c again... but this is painful
}
```

You'd have to shuttle every value in and out of every function call. The code becomes a logistics nightmare. This is exactly the problem that **borrowing** solves — you'll see in [[04-borrowing-and-references]] how `&` lets a function *use* a value without *taking* it.

> **Pattern:** When you find yourself writing functions that return their arguments just to give ownership back, that's a sign you should be borrowing instead of moving. Borrowing lets you *use* a value without *taking* it.

## Real-World Scenario: Reasoning About Ownership

**Thinking:** Let's see how ownership thinking plays out in a slightly more realistic scenario. Say we're building a user registry. We need to create a user, format a welcome message, and log the creation. How do we decide which function should own what?

```rust
fn format_welcome(username: &str) -> String {
    format!("Welcome, {username}! Your account is ready.")
}

fn log_creation(username: &str) {
    println!("[LOG] Created user: {username}");
}

fn create_user(username: String) {
    let welcome = format_welcome(&username);
    log_creation(&username);
    println!("{welcome}");
    // username is dropped here — we're done with it
}

fn main() {
    let name = String::from("Alice");
    create_user(name);
    // name was moved into create_user — we can't use it here
    // that's fine — create_user is the logical "end of the line" for this data
}
```

**Thinking through the design decisions:**

- `create_user` takes `username: String` (takes ownership) because it's the final consumer — after this function, we don't need the username anymore. Taking ownership makes this explicit.
- `format_welcome` and `log_creation` take `&str` (borrowing) because they just *read* the username — they don't need to own it or keep it around. (We'll cover borrowing fully in [[04-borrowing-and-references]], but the intuition is: `&` means "I'm just looking, not taking.")
- `welcome` is a new `String` created by `format!` — `format_welcome` owns it, then returns it to `create_user`.

The general rule: **functions that consume or store data should take ownership. Functions that only read data should borrow.**

Let's trace the ownership flow through this program:

```
main:
  name (String) ──── owned by main
       │
       └──→ create_user(name)  ──── ownership transferred to create_user
                  │
                  ├── &username → format_welcome()  ──── borrowed (read-only)
                  ├── &username → log_creation()     ──── borrowed (read-only)
                  │
                  └── } ──── username dropped here, heap memory freed
```

This is how you should mentally trace any Rust program. Follow the ownership: who creates it, who takes it, who borrows it, who drops it.

> 🤔 **Think Stop:** In the code above, what if `main` needed to use `name` after calling `create_user`?
> You can't — it was moved. Think of at least two different approaches to solve this.
> Which one would you pick for a `name` that's used in three different function calls?
> (Hint: one approach costs nothing at runtime. The other allocates new memory.)

## Common Mistakes and Coding Traps

### Conceptual Misconceptions

❌ **Mistake:** "Move means the data is physically relocated in memory."
✅ **Reality:** The heap data stays put. Only the 24 bytes of stack metadata are copied, and the old variable is invalidated. Nothing actually moves in memory — "move" is about ownership transfer, not memory transfer.

❌ **Mistake:** "I should `.clone()` everything to avoid move errors."
✅ **Reality:** Clone works but it's the wrong instinct. It means "I want two independent copies of this data, and I'll pay for the heap allocation." Reach for borrowing (`&`) first — clone only when you genuinely need two separate copies.

❌ **Mistake:** "Ownership is like reference counting."
✅ **Reality:** Reference counting (`Rc<T>`) is a *separate* mechanism for shared ownership — it has runtime overhead. Plain ownership is always exactly one owner, enforced at compile time with zero runtime cost. They solve different problems.

❌ **Mistake:** "The borrow checker is an annoyance I have to work around."
✅ **Reality:** The borrow checker is catching real bugs. Every time it stops your code from compiling, there's a concrete memory safety violation it's preventing. Learn to read its errors as "here's the bug you were about to write."

### Coding Traps

| Trap | Symptom | Fix |
|------|---------|-----|
| Using a variable after passing it to a function | `error[E0382]: borrow of moved value` | Take a reference (`&`) instead, or restructure ownership |
| Cloning inside a loop to "fix" move errors | Code compiles but runs O(n²) or eats memory | Move the value out of the loop, or borrow it inside the loop |
| Trying to return a reference to a local variable | `error[E0106]: missing lifetime specifier` | Return an owned value (`String` instead of `&str`) or restructure |
| Assuming `let s2 = s1` copies the String | Confusion when `s1` becomes unusable | Remember: heap types move, stack types copy. Use `.clone()` for explicit copies |
| Calling `.clone()` on a `&str` expecting a `&str` back | Type mismatch — `.clone()` on `&str` gives `String` | Use `.to_string()` or `.to_owned()` when you want the conversion to be explicit |

## Pattern Summary

1. **"What bug is it preventing?"** — When the compiler rejects your code, don't ask "how do I make this compile?" First ask "what memory bug would this cause if it compiled?"
2. **"What does this type store?"** — Copy vs. Move comes down to: is it cheap stack data, or does it own heap resources? Check the type, and the behavior is predictable.
3. **"Who needs this data last?"** — The function that uses the data last should own it. Everyone else should borrow. This is the core ownership design question.
4. **"Is the cost visible?"** — Rust wants every expensive operation to be visible in the code. Moves are free (just pointer copies). Clones are expensive (heap allocation). If you don't see `.clone()`, no deep copy is happening.

## Key Takeaways

1. Every value in Rust has exactly one owner; when the owner goes out of scope, the value is freed.
2. Assignment of heap-owning types is a **move** — the source variable becomes invalid.
3. Stack-only types implementing the `Copy` trait are duplicated on assignment instead of moved.
4. Passing a value to a function transfers ownership — just like `let param = arg`.
5. Rust's move semantics prevent double-free, use-after-free, and hidden deep copies — at compile time, with zero runtime cost.
6. When the compiler blocks your code, it's preventing a specific memory bug. Read the error to understand which one.

## What's Next

- Ready for: [[04-borrowing-and-references]] — how to use values without taking ownership (this solves the awkward "return everything back" pattern)
- Related: [[02-functions-and-control-flow]] — understanding scope is key to understanding when values are dropped
- Deep dive: [[09-smart-pointers]] — `Box`, `Rc`, and `Arc` for when single ownership isn't enough
