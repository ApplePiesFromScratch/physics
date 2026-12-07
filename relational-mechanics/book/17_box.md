# Unit 17: A box, and the order of trades

> **BIG QUESTION.** The books close exactly. Is the model then right?

No. This unit shows a box whose books close on every latch while its air does nonsense. And the fix is the one the
spring needed in Unit 9.

A square box of 16 × 16 places is given a stir: a ring of momentum, turning. Two ways to run the same trades:
- **together:** every trade, PUSH, DRAG and MOVE, reads the latch as it was found, and all are handed on at once;
- **momentum first:** PUSH and DRAG are handed on first. Then MOVE carries stuff by the momentum as it now is.

### Demonstration 1: the same stir, two orders

```python
from relmech.fluid import Fluid
def stirred(plant):
    b = Fluid(16, 16); b.plant = plant
    for y in range(4, 12): b.poke(4, y, dmy=-40); b.poke(11, y, dmy=40)
    for x in range(4, 12): b.poke(x, 4, dmx=40); b.poke(x, 11, dmx=-40)
    books = all(b.latch() is None and all(b.books()) for _ in range(400))
    return b, books
for plant in (None, "together"):
    b, books = stirred(plant)
    print("%-15s books every latch: %s | stuff from %d to %d (it started at 1000 everywhere)" % (
        "momentum first" if plant is None else "together", books, min(b.s), max(b.s)))
```

```text
momentum first  books every latch: True | stuff from 995 to 1003 (it started at 1000 everywhere)
together        books every latch: True | stuff from 116 to 6465 (it started at 1000 everywhere)
```

Both runs keep every book on every latch. One keeps the air within a few units of 1000. The other piles it from 116 to
6,465: waves that grow every round. Its books are perfect.

> **WHY DOES THIS WORK?** Updating stuff and momentum from the same old values at once feeds each wave a little more
> every round. Handing on momentum first, then letting it carry the stuff, is the order that keeps the spring's
> relation exactly, and here it keeps the air's waves from growing. The books cannot tell the two apart, because both
> are made only of transfers. Books guard conservation. They do not guard working (guide 23, #16).

### What catches it

A **range check with a kill line written first**: "the stuff stays within 10 % of its start". The box run together
fails it at latch 78. The books never would.

### Demonstration 2: the turning, read at three cuts

```python
b, _ = stirred(None)
fresh, _ = (lambda: (Fluid(16, 16), None))()
for y in range(4, 12): fresh.poke(4, y, dmy=-40); fresh.poke(11, y, dmy=40)
for x in range(4, 12): fresh.poke(x, 4, dmx=40); fresh.poke(x, 11, dmx=-40)
print("turning round loop 7 at (4,4): at the stir", fresh.turning(4, 4, 7), "| after 400 latches", b.turning(4, 4, 7))
print("after 400 latches, loop 3 at (6,6):", b.turning(6, 6, 3), "| loop 15 at (0,0):", b.turning(0, 0, 15))
```

```text
turning round loop 7 at (4,4): at the stir 1120 | after 400 latches -1
after 400 latches, loop 3 at (6,6): 2 | loop 15 at (0,0): 9
```

The stir spins down: drag and the walls take it. Each loop size reads a different turning. None of them is "the"
turning of the box. Each is a reading at its cut.

### Try It Yourself

Run the box together, and test the kill line "stuff within 10 % of its start" after every latch. At which latch does it
first fail?

*Answer:* latch 78. Its books are closed at that latch and at every other (checked below).

### Practice

1. Write a kill line for the together-run that fails before latch 200.
2. Why can't a book catch growing waves?
3. Name the two units where the order of trades decided what was kept.

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
stirred(None)[1] and stirred("together")[1]
min(stirred(None)[0].s) >= 900 and max(stirred(None)[0].s) <= 1100
max(stirred("together")[0].s) > 1100
do bt = Fluid(16, 16); bt.plant = "together"
do for y in range(4, 12): bt.poke(4, y, dmy=-40); bt.poke(11, y, dmy=40)
do for x in range(4, 12): bt.poke(x, 4, dmx=40); bt.poke(x, 11, dmx=-40)
do first = None
do for n in range(1, 401):
do     bt.latch()
do     if first is None and (min(bt.s) < 900 or max(bt.s) > 1100): first = n
first == 78 and all(bt.books())
```
</details>
