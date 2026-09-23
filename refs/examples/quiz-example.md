# Quiz: 03. Ownership — Rust's Core Design

- Chapter: [[chapters/03-ownership]]
- Date generated: 2026-04-21
- Date taken: 2026-04-21
- Score: 4/5

> Take this quiz in chat (REVIEW mode) before reading the answer key below.

---

## Q1: Core rule recall
**Type:** concept
**Concepts tested:** ownership (KUD: Know)
**Question:** What are Rust's three ownership rules? State them in your own words.

**Learner confidence:** High
**Expected answer:** (1) Every value has one owner. (2) Value is dropped when owner leaves scope. (3) Only one owner at a time.

**Learner answer:** Every value has one owner, when the variable goes out of scope the value is freed, and you can't have two owners.

**Judgment:** ✅ correct
**Note:** Clear and accurate paraphrase.

---

## Q2: Trace the code
**Type:** code-read
**Concepts tested:** move semantics (KUD: Know)
**Question:** What does this print? If it doesn't compile, explain why.
```rust
let a = String::from("hi");
let b = a;
let c = b;
println!("{}", a);
```

**Learner confidence:** Medium
**Expected answer:** Does not compile. `a` was moved to `b`, so `a` is invalid when used in println.

**Learner answer:** Won't compile because a was moved to b. The string is now owned by c actually but the error is about a.

**Judgment:** ✅ correct
**Note:** Good — correctly identified the move chain and the specific error point.

---

## Q3: Copy vs Move
**Type:** compare
**Concepts tested:** Copy trait, move semantics (KUD: Understand)
**Question:** Why does `let x = 5; let y = x;` leave both valid, but `let s1 = String::from("hi"); let s2 = s1;` invalidates s1?

**Learner confidence:** High
**Expected answer:** Integers implement Copy (cheap stack-only duplication). String owns heap data — copying the pointer would cause double-free, so Rust moves instead.

**Learner answer:** Because integers are on the stack and Strings are on the heap.

**Judgment:** ⚠️ partial
**Note:** Correct observation but missing the *why* — the double-free problem that motivates the design. Review the "Why Don't Integers Move?" section of [[chapters/03-ownership]].
**Process note:** The answer names where the data lives instead of what would go wrong. For "why" questions about a language design, check your answer against the failure the design prevents (here: two owners freeing the same heap allocation), not the mechanism's location.

---

## Q4: Misconception check
**Type:** debug
**Concepts tested:** Clone trait (KUD: Do)
**Question:** A student writes `.clone()` on every String to fix compiler errors. Why is this a bad habit, and what should they reach for instead?

**Learner confidence:** Medium
**Expected answer:** Clone duplicates heap data — unnecessary cost. Usually the function doesn't need ownership at all; restructure so ownership is returned to the caller, or borrow with `&` (previewed here, covered fully in Ch 04).

**Learner answer:** Clone makes unnecessary copies. Use references with & instead so you borrow the value without taking ownership.

**Judgment:** ✅ correct
**Note:** Solid understanding of the clone-vs-borrow tradeoff.

---

## Q5: Function ownership
**Type:** code-write
**Concepts tested:** ownership transfer in function calls (KUD: Do)
**Question:** Write `fn return_text(s: String) -> String` to return the same owned text. Show how the caller regains ownership and explain which old binding is no longer usable.

**Learner confidence:** Low
**Expected answer:** `fn return_text(s: String) -> String { s }`. A caller can write `let a = String::from("hi"); let b = return_text(a);`. The argument moves from `a` into the function, then to `b` on return; `a` is no longer usable. Equivalent names and formatting are valid.

**Learner answer:** fn return_text(s: String) -> String { s }
let a = String::from("hi");
let b = return_text(a);
Now b owns the String; a was moved and cannot be used.

**Judgment:** ✅ correct
**Note:** The implementation and call correctly demonstrate ownership transfer into and out of the function. No untaught string-processing methods are needed.

---

## Confidence Calibration

| Q | Topic | Predicted | Actual | Match? |
|---|-------|-----------|--------|--------|
| 1 | ownership rules | High | ✅ | ✅ calibrated |
| 2 | move semantics | Medium | ✅ | ✅ calibrated |
| 3 | Copy trait vs move | High | ⚠️ | ⚠️ overconfident |
| 4 | Clone trait | Medium | ✅ | ✅ calibrated |
| 5 | ownership in function calls | Low | ✅ | ⚠️ underconfident |

**Patterns:** No consistent bias (single mismatch in each direction). Overconfident on the "why" behind Copy vs Move (Q3); underconfident on code-writing (Q5) — the learner's writing skill is stronger than they predict.
