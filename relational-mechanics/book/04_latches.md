# Unit 4: Latches, not time

> **BIG QUESTION.** Every physics course writes `t` and lets things happen "in" it. What happens without it?

Nothing is lost. A **latch** is one round in which every trade is read and then handed on. The count of latches is a
place like any other: it gains one each round. "How long" is a gap between two counts. "How fast" is a rate between
two Readings, as in *Every Number Is a Rule*: a comparison, not a property of one quantity.

### Demonstration 1: a rate between two counts

```python
from relmech.carry import Carry
pulses = Carry(4, 3)                  # a rule: 4 pulses for every 3 latches
latch = 0
seen = []
for _ in range(12):
    latch += 1
    if pulses.tick():
        seen.append(latch)
print("latches with a pulse:", seen)
print("pulses", pulses.count, "against latches", latch, "-> rate", Fraction(pulses.count, latch))
```

```text
latches with a pulse: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
pulses 16 against latches 12 -> rate 4/3
```

The rate 4/3 is not a speed "per second". It compares two counts, pulses and latches, and both are held in places.

### Demonstration 2: when two things meet

```python
a, b = Carry(3, 5), Carry(2, 5)       # a covers 3 places every 5 latches, b covers 2; b starts 7 places ahead
pa, pb, n = 0, 7, 0
while pa < pb:
    n += 1; pa += a.tick(); pb += b.tick()
print("they meet at place", pa, "after", n, "latches")
```

```text
they meet at place 19 after 32 latches
```

"When" is read off the counts. On average the gap closes by 1 place every 5 latches, so a formula says 7 places
takes 35 latches. The rule says 32. Each carry gives its pulses at particular latches (its phase), and the gap of 7 is
gone at latch 32, three latches before the average says. The formula is a second claim about the rule, and here it is
wrong by 3 (guide 23, #6: run the moves). No `t` was needed to say any of it.

> **WHY DOES THIS WORK?** A clock is itself a counter of some regular process, read by comparing it with another. Taking
> the latch count as the comparison quantity is the same move with nothing hidden. In *Every Number Is a Rule*, the
> comparison quantity is seeded with `isolate(0, 1)`. Here it is seeded with latch 0 and fed one each round.

### Try It Yourself

Carry(5, 2) runs for 9 latches. How many pulses, and what carry is left?

*Answer:* 9 × 5 = 45 = 22 × 2 + 1, so 22 pulses, with 1 carried.

### Practice

1. Two runners move 2 places every 3 latches and 1 place every 2 latches. The faster starts 4 places behind. When does
   it catch up?
2. Why is "the rate of a quantity" an incomplete phrase?
3. A chip's cycle counter stops while the chip sleeps. Can it be a clock? (Guide 23, #21.)

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
seen == list(range(1, 13))
Fraction(pulses.count, latch) == Fraction(4, 3)
(pa, n) == (19, 32)
```
</details>
