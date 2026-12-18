# GCD (Greatest Common Divisor)

Striver Step 1, basic maths. Notes from Day 1 of the prep tracker.

---

## 1. Why it exists

Whenever you split, group or simplify things evenly, a shared chunk size appears.

- 12 apples + 18 oranges into identical gift bags with nothing left over: the most bags you can make is gcd(12, 18) = **6**.
- Simplifying a fraction: 12/18 → divide top and bottom by 6 → **2/3**.
- Tiles: the biggest square tile that covers a 12 × 18 floor with no cutting has side 6.

**GCD(a, b) = the largest number that divides both a and b.**

Why an answer always exists:
- A divisor can never be bigger than the smaller number, so only `1 … min(a, b)` need testing.
- `1` divides everything, so the list is never empty.
- A non-empty, finite list always has a largest element.

---

## 2. Brute force

Try every candidate from `min(a, b)` down to 1. The first one that divides both is the answer.

```python
def gcd(a, b):
    for d in range(min(a, b), 0, -1):
        if a % d == 0 and b % d == 0:
            return d
```

- Worst case: no early hit, so the loop runs about `min(a, b)` times → **O(min(a, b))**.
- Example of the worst case: `gcd(1_000_000, 999_999)`. The answer is 1, so it tries every candidate down to 1.
- For a, b around 10⁹ that is about a billion steps, far too slow. At 10⁸ steps/s that is 10 s, and in Python (about 10⁷ steps/s) about 100 s. A typical limit is about 1 s.
- Keep **steps** and **seconds** separate: 10⁹ is a step count, not a time.

---

## 3. Euclid's idea

Any `d` that divides both `a` and `b` also divides their difference `a − b` (both are built from `d`-sized blocks, so subtracting leaves `d`-sized blocks). So replacing the bigger number by the difference does not change the GCD.

Subtracting `b` repeatedly is exactly what `a % b` does in one go:

```txt
gcd(a, b) = gcd(b, a % b)      gcd(a, 0) = a
```

```txt
gcd(48, 18) → gcd(18, 12) → gcd(12, 6) → gcd(6, 0) → 6
```

Subtraction-only version (correct, but slow):

```python
def gcd(a, b):
    if b == 0:
        return a
    if a < b:
        return gcd(b, a)
    return gcd(b, a - b)
```

`gcd(1_000_000, 1)` subtracts 1 each call, so about 10⁶ calls (and Python's recursion limit of about 1000 would crash first). The `%` version does all those subtractions at once.

### Why `a % b` shrinks fast

The remainder is always **less than a/2**:
- If `b ≤ a/2`: the remainder is `< b ≤ a/2`.
- If `b > a/2`: the quotient is 1, so the remainder is `a − b < a/2`.

So the numbers at least halve every two steps → about log₂ of the input steps → **O(log min(a, b))**.
