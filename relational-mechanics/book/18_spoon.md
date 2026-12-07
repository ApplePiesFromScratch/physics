# Unit 18: A spoon, and the whirlpool

> **BIG QUESTION.** James's coffee: stir a cup, take the spoon out, and the swirl goes on, then fades into simpler
> motion. In this physics, what is the swirl?

A configuration of the flowing, under constraint. It is never stored. A **spoon** puts turning momentum into a ring of
places each latch, through a counted door. Drag and the walls take it out. While the spoon stirs, the turning climbs
to where what goes in balances what drag takes. When the spoon stops, the pattern spreads outward and fades.

### Demonstration 1: stir, then stop

```python
from relmech.fluid import Fluid
b = Fluid(16, 16)
rows = []
for n in range(1, 801):
    if n <= 400: b.spoon(4, 4, 7, 6)            # 6 of momentum round the ring each latch, door "spoon"
    b.latch()
    if n % 100 == 0: rows.append((n, b.turning(4, 4, 7), b.turning(6, 6, 3), b.turning(1, 1, 13)))
print("latch  loop7  loop3  loop13")
for r in rows: print("%5d %6d %6d %7d" % r)
print("books (momentum = start + walls + spoon):", b.books(), "| stuff from", min(b.s), "to", max(b.s))
```

```text
latch  loop7  loop3  loop13
  100   2540    420    1007
  200   3084    551    2229
  300   3333    589    3051
  400   3477    613    3523
  500   1289    229    2677
  600    745     82    1672
  700    242     38     657
  800     47     14     103
books (momentum = start + walls + spoon): (True, True, True) | stuff from 995 to 1003
```

### Demonstration 2: a stronger spoon

```python
c = Fluid(16, 16)
for n in range(400): c.spoon(4, 4, 7, 12); c.latch()
print("spoon 6 -> loop 7 reads", rows[3][1], "at latch 400; spoon 12 ->", c.turning(4, 4, 7))
```

```text
spoon 6 -> loop 7 reads 3477 at latch 400; spoon 12 -> 6066
```

Doubling the spoon does not double the plateau. Drag grows faster than the turning it drains, which is a reading of
these rules, at this cut.

> **WHY DOES THIS WORK?** The spoon is a door, so momentum's books include it. The turning is a reading: the rate
> carried round a loop. While stirred, the turning rises until the drain matches the feed. That is a configuration held
> by its constraints, the spoon, the drag and the walls, and nothing in the rules is a "whirlpool". Once unstirred,
> the outer loop (13) keeps turning after the inner loop has faded: the pattern spreads outward into simpler motion and
> is taken by drag. That is James's coffee, read as trades.

### Try It Yourself

Where does the turning go when the spoon stops?

*Answer:* into drag between neighbours (momentum traded toward evenness) and into the walls (their door). The books
show exactly how much the walls took, every latch.

### Practice

1. Make the drag share half as big. Predict, then run: does the plateau rise?
2. Why does the outer loop keep turning longer than the inner one?
3. What would a "whirlpool" be in LACE's terms?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
b.books() == (True, True, True)
rows[3][1] > rows[0][1] > 0 and rows[7][1] < rows[4][1] < rows[3][1]
rows[5][3] > rows[5][1]
c.turning(4, 4, 7) < 2 * rows[3][1]
```
</details>
