# Interview Answers — Day 9 PM (Tuples & Sets)

---

## Q1 — Tuple Immutability Trap

```python
t = ([1, 2], [3, 4])
t[0][0] = 99
print(t)   # ([99, 2], [3, 4])
```

### Does it work?
**Yes — and that is the trap.**

### Explanation

Tuples are immutable: you cannot reassign their *slots*.

```python
t[0] = [99, 2]   # ❌ TypeError: 'tuple' object does not support item assignment
```

However, `t[0]` holds a **reference** to a list object, not the list values themselves. The tuple protects the reference — it will always point to that same list — but it has no control over what happens *inside* the list.

```
Memory model:
┌────────────────────────┐
│  tuple  t              │
│  slot[0] ──────────────┼──→  list [1, 2]   ← mutable object
│  slot[1] ──────────────┼──→  list [3, 4]
└────────────────────────┘
```

When we write `t[0][0] = 99`:
1. `t[0]` → look up slot 0 of the tuple → returns the list `[1, 2]`. ✅ (read, not reassign)
2. `[0] = 99` → mutate the **list**. ✅ (lists are mutable)

### What this reveals about tuple immutability
Tuple immutability is **shallow** — it guarantees the *identity* of its elements, not the *content* of those elements. If a tuple contains mutable objects (lists, dicts, sets), those objects can still be modified through other references. True deep immutability requires that every nested object also be immutable (e.g. using `tuple` of `tuple`s, or `frozenset`s).

---

## Q2 — Duplicate Detection with Sets (O(n))

```python
def find_duplicates(lst: list) -> set:
    """
    Return the set of elements that appear more than once in lst.

    Strategy:
      - Maintain two sets: `seen` (encountered at least once) and
        `duplicates` (encountered more than once).
      - Single pass → O(n) time, O(n) space.
      - No Counter, no nested loops.
    """
    seen       = set()
    duplicates = set()

    for item in lst:
        if item in seen:        # O(1) set lookup
            duplicates.add(item)
        else:
            seen.add(item)

    return duplicates


# Tests
print(find_duplicates([1, 2, 3, 2, 4, 3, 5]))   # {2, 3}
print(find_duplicates([1, 1, 1, 1]))              # {1}
print(find_duplicates([1, 2, 3]))                 # set()
print(find_duplicates([]))                         # set()
```

**Why O(n)?**
- One `for` loop → O(n) iterations.
- Each `in seen` check and `set.add()` is O(1) on average.
- Total: **O(n)** time, **O(n)** space.

---

## Q3 — Debug: `unique_to_each`

### Buggy Code
```python
def unique_to_each(a, b):
    result = set(a) - set(b)   # Only elements in a but NOT in b
    return list(result)

unique_to_each([1, 2, 3], [3, 4, 5])
# Expected: [1, 2, 4, 5]
# Actual:   [1, 2]
```

### Why it's wrong
`set(a) - set(b)` is a **one-directional difference**: it gives elements in `a` that are absent from `b`. It completely ignores elements in `b` that are absent from `a` (here: `4` and `5`).

### Fix — use **symmetric difference** (`^`)
```python
def unique_to_each(a: list, b: list) -> list:
    """
    Return elements that are unique to each list —
    i.e. present in one but NOT both.
    Uses symmetric difference (^).
    """
    return list(set(a) ^ set(b))


print(unique_to_each([1, 2, 3], [3, 4, 5]))   # [1, 2, 4, 5] ✅
```

The **symmetric difference** `A ^ B` is equivalent to `(A - B) | (B - A)`:
- From `a`: `{1, 2}` (not in b)
- From `b`: `{4, 5}` (not in a)
- Combined: `{1, 2, 4, 5}`

Note: The result is a set, so the output order is not guaranteed. Sort if stable ordering is required: `return sorted(set(a) ^ set(b))`.
