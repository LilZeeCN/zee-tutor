# Quiz: Ownership — Rust's Big Idea

- Chapter: [[chapters/03-ownership]]
- Date generated: 2026-04-21
- Date taken: 2026-04-21
- Score: 4/5

---

## Q1: Core rule recall
**Type:** concept
**Question:** What are Rust's three ownership rules? State them in your own words.

**Expected answer:** (1) Every value has one owner. (2) Value is dropped when owner leaves scope. (3) Only one owner at a time.

**Learner answer:** Every value has one owner, when the variable goes out of scope the value is freed, and you can't have two owners.

**Judgment:** ✅ correct
**Note:** Clear and accurate paraphrase.

---

## Q2: Trace the code
**Type:** code-read
**Question:** What does this print? If it doesn't compile, explain why.
```rust
let a = String::from("hi");
let b = a;
let c = b;
println!("{}", a);
```

**Expected answer:** Does not compile. `a` was moved to `b`, so `a` is invalid when used in println.

**Learner answer:** Won't compile because a was moved to b. The string is now owned by c actually but the error is about a.

**Judgment:** ✅ correct
**Note:** Good — correctly identified the move chain and the specific error point.

---

## Q3: Copy vs Move
**Type:** compare
**Question:** Why does `let x = 5; let y = x;` leave both valid, but `let s1 = String::from("hi"); let s2 = s1;` invalidates s1?

**Expected answer:** Integers implement Copy (cheap stack-only duplication). String owns heap data — copying the pointer would cause double-free, so Rust moves instead.

**Learner answer:** Because integers are on the stack and Strings are on the heap.

**Judgment:** ⚠️ partial
**Note:** Correct observation but missing the *why* — the double-free problem that motivates the design. Review the "Why Move Instead of Copy?" section.

---

## Q4: Misconception check
**Type:** debug
**Question:** A student writes `.clone()` on every String to fix compiler errors. Why is this a bad habit, and what should they reach for instead?

**Expected answer:** Clone duplicates heap data — unnecessary cost. Use borrowing (&) to access data without transferring ownership.

**Learner answer:** Clone makes unnecessary copies. Use references with & instead so you borrow the value without taking ownership.

**Judgment:** ✅ correct
**Note:** Solid understanding of the clone-vs-borrow tradeoff.

---

## Q5: Function ownership
**Type:** code-write
**Question:** Write a function `first_word(s: String) -> String` that returns the first word. Then explain what problem this signature creates for the caller.

**Expected answer:** The function takes ownership of s, so the caller can't use the original string afterward. A better signature would borrow: `fn first_word(s: &str) -> &str`.

**Learner answer:** fn first_word(s: String) -> String { s.split_whitespace().next().unwrap().to_string() } The problem is the caller loses s after passing it in.

**Judgment:** ✅ correct
**Note:** Code works. Correctly identified the ownership transfer problem. Could also mention the better &str signature.
