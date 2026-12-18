# Time Complexity (Big-O)

Striver Step 1. Notes from Day 1 of the prep tracker.

---

## 1. Why it exists

"My code runs in 2 seconds" says almost nothing. A faster machine, or C++ instead of Python, changes that number.

The question that matters is:

> If the input gets 10× bigger, what happens to the work?

So we **count basic steps as a function of input size `n`** instead of measuring seconds.

---

## 2. Drop constants, keep the dominant term

```txt
3n² + 50n + 7   →   O(n²)
5n              →   O(n)
1000n           →   O(n)
```

- The **constant** (the 5, the 1000) depends on machine and language. It scales the whole line up or down but never changes how the work *grows*.
- The **power** (the `²`) is a property of the algorithm itself. No machine can change it.
- At large `n` the biggest term dwarfs the rest, so the smaller terms go too.

Careful: in `5n` the **5** is the constant. The **n is not**. Doubling the input doubles the work.

---

## 3. Big-O only describes large n

`1000·n` vs `n²`:

| n | 1000·n | n² | faster |
|---|---|---|---|
| 10 | 10,000 | 100 | n² |
| 1000 | 1,000,000 | 1,000,000 | break-even |
| 1,000,000 | 10⁹ | 10¹² | 1000·n |

A worse growth rate always loses eventually, however small its constant. For tiny inputs the "worse" algorithm can be faster.

Vocabulary: `n²` is **quadratic**. **Exponential** means the variable is in the exponent (`2ⁿ`), which is far worse.

---

## 4. The growth-factor rule

If the work grows like `n^p` and the input grows by a factor `k`, the work grows by **k^p**. The constant never appears.

| Growth | Input ×3 | Work grows by |
|---|---|---|
| n | 3¹ | ×3 |
| n² | 3² | ×9 |
| n³ | 3³ | ×27 |

Worked example, `7n²` with the input tripled:

```txt
new = 7·(3n)² = 7·9·n²
old = 7·n²
new / old = 9      (the 7 and n² cancel)
```

Mental picture:
- **O(n)**: check homework papers, one minute each. Twice the papers, twice the time.
- **O(n²)**: every student shakes hands with every other. That is an n × n grid, so doubling the students makes the grid 2 × 2 = 4× bigger.

---

## 5. Reading a loop

Ask one question: **how many times does the innermost line run, as a function of n?**

```python
# one loop → O(n)
for i in range(n):
    print(i)
```

```python
# nested loops multiply → O(n²)
for i in range(n):
    for j in range(n):
        print(i, j)
```

```python
# sequential loops add → n + n = 2n → O(n)
for i in range(n): ...
for j in range(n): ...
```

Nested = **multiply**. One after another = **add**.

```python
# inner loop is a constant → n × 3 = 3n → O(n)
for i in range(n):
    for j in range(3):
        print(i, j)
```

A constant inner loop does not make the whole thing O(1). The outer loop still runs n times.

```python
# inner bound depends on i → 0 + 1 + 2 + … + (n−1) = n(n−1)/2 → O(n²)
for i in range(n):
    for j in range(i):
        print(i, j)
```

- **A Big-O answer may only use `n`.** `i` is a loop variable that changes every pass, so `O(i·n)` is not an answer. Make a table of what the inner loop does for each `i`, add it up, then express the total in `n`.
- n = 5: inner runs 0, 1, 2, 3, 4 times, so 10 prints.
- `0 + 1 + … + (n−1) = n(n−1)/2 = (n² − n)/2`. Drop the constant `½` and the smaller `n` term, leaving **O(n²)**.

---

## 6. Loops that double or halve → O(log n)

```python
i = 1
while i < n:
    i *= 2        # i goes 1, 2, 4, 8, 16, …
```

`i` doesn't step by 1, it doubles. The body runs once for each value of `i` that is `< n`:

| n | values of i that run | passes |
|---|---|---|
| 16 | 1, 2, 4, 8 | 4 |
| 64 | 1, 2, 4, 8, 16, 32 | 6 |

(`i = 64` is only the failed check that stops the loop, not a pass.)

- Passes = "how many times can I double 1 before reaching n?" = **log₂ n**.
- Doubling n adds just **one** pass.
- Halving (`n //= 2`, binary search) is the same pattern run backwards: how many times can I halve n before reaching 1?
- The base of the log doesn't matter in Big-O, so write **O(log n)**.

Rough sizes (`2¹⁰ ≈ 1000`, so `10⁶ ≈ 2²⁰`):

| n | O(log n) passes | O(n) passes |
|---|---|---|
| 1,000 | ~10 | 1,000 |
| 1,000,000 | ~20 | 1,000,000 |
| 1,000,000,000 | ~30 | 1,000,000,000 |

Any loop that multiplies or divides its variable by a constant each pass is O(log n). The doubling loop climbs 1 → n and the halving loop falls n → 1, so they take the same number of steps.

---

## 7. Harmonic loop → O(n log n)

```python
for i in range(1, n + 1):
    j = i
    while j <= n:
        j += i        # inner loop steps by i
```

The inner loop runs about `n / i` times. For n = 8:

| i | inner runs |
|---|---|
| 1 | 8 |
| 2 | 4 |
| 3 | 2 |
| 4 | 2 |
| 5–8 | 1 each |

Total = 20. In general: `n/1 + n/2 + n/3 + … + n/n = n · (1 + 1/2 + 1/3 + … + 1/n) ≈ n · log n`.

- Pattern to remember: an outer loop over n whose inner loop **steps by `i`** is **O(n log n)**.
- It is not O(n²), because the inner loop shrinks as `i` grows.
- Same sum as the Sieve of Eratosthenes (crossing off multiples of each number), where it is tightened to O(n log log n).
- The proof that `1 + 1/2 + … ≈ log n` needs calculus. For interviews, memorise the pattern.

For n = 8: n = 8, n log n = 24, n² = 64. The real count, 20, is close to n log n.

Check for n = 12 (`12 // i` for i = 1..12): 12+6+4+3+2+2+1+1+1+1+1+1 = **35**, close to n log n ≈ 43 and far from n² = 144.

---

## 8. Cheat sheet: what the loop shape tells you

| Loop shape | Complexity |
|---|---|
| one loop, step 1 | O(n) |
| `i *= 2` or `n //= 2` | O(log n) |
| nested, both to n | O(n²) |
| nested, inner `range(i)` | O(n²) |
| nested, inner is a constant | O(n) |
| outer to n, inner steps by `i` | O(n log n) |
| loops one after another | add them, keep the biggest |

Order, small to large: `1 < log n < n < n log n < n² < n³ < 2ⁿ`.
- harmonic loops (`n/1 + n/2 + n/3 + …`)
