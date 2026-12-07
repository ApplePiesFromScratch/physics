# Unit 5: The carry, a rate in whole numbers

> **BIG QUESTION.** A chip has no fractions to spare. How does it run a rate like 4/3 exactly, for ever?

With a **carry**. Each latch, add the rate's top to a carried amount. While the carry holds at least the bottom, take
the bottom off and give a pulse. Nothing is rounded away: the remainder is kept and comes back.

### Demonstration 1: a hundred thousand latches, nothing lost

```python
from relmech.carry import Carry
c = Carry(4, 3)
held = all(c.tick() is not None and c.books() for _ in range(100000))
print("pulses:", c.count, " carry left:", c.carry, " books every latch:", held)
```

```text
pulses: 133333  carry left: 1  books every latch: True
```

The books here: pulses × 3 + carry = latches × 4, and 0 ≤ carry < 3. Both hold at every latch.

### Demonstration 2: the planted `if`

```python
def run_carry():
    e = Carry(4, 3)
    for _ in range(100000): e.tick()
    return e
e = planted("if", run_carry)                   # the same carry, with `if` where `while` belongs
print("with `if` instead of `while`:", e.count, "pulses; books:", e.books())
```

```text
with `if` instead of `while`: 100000 pulses; books: False
```

With `if`, a latch can give at most one pulse. For a rate over 1 the carry then grows without bound, and pulses are
lost. The books say so (the carry passes 3).

> **WHY DOES THIS WORK?** The carry is the place where the part of a rate that has not yet become a whole pulse waits.
> It is held, not discarded, so the count of pulses is forced to equal the rate × latches, to within one pulse at
> every latch. Landing on whole numbers happens once, at the edge, where a pulse is given (guide 23, #14).

### Try It Yourself

Run Carry(2, 7) by hand for 7 latches. On which latches does it pulse?

*Answer:* the carry goes 2, 4, 6, 8 → pulse (1), 3, 5, 7 → pulse (0). Pulses on latches 4 and 7.

### Practice

1. Why does `while` matter only when the top is larger than the bottom?
2. How would you run a rate of 355/113 on an 8-bit chip without overflow?
3. A motor should turn 7 steps every 5 latches. Write its carry, and its books.

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
(c.count, c.carry) == (133333, 1)
held
e.books() == False
```
</details>
