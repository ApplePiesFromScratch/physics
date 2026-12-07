# Unit 20: Checking, so a book can be wrong

> **BIG QUESTION.** Every unit's checks passed. How do we know a check could have failed?

By planting a fault it must catch. A check that has never failed on purpose is a promise nobody tested. A promise
never tested reads as kept: the unbroken promise, the hidden boolean, the same mistake as Unit 15's trusting sender.
These are the habits of this book, from *Every Number Is a Rule*'s guide 23.

### Demonstration 1: every planted fault in this book, caught

```python
from relmech.carry import Carry
from relmech.mech import Line
from relmech.fluid import Fluid
def carry_run():
    c = Carry(4, 3)
    for _ in range(1000): c.tick()
    return c.books()
def spring_run():
    L = Line(); L.body("b", 5, 3); L.spring("b", "wall@0", Fraction(1, 2), 0)
    for _ in range(10): L.latch()
    return L.P.books()
def box_run(plant):
    b = Fluid(16, 16); b.plant = plant
    for y in range(4, 12): b.poke(4, y, dmy=-40); b.poke(11, y, dmy=40)
    for _ in range(300): b.latch()
    return min(b.s) >= 900 and max(b.s) <= 1100 and all(b.books())
P = Places(["stuff"]); P.put("stuff", 0, 10); P.assign("stuff", 0, 11)
rows = [
    ("a value set, not traded (Unit 3)", True, P.books()),
    ("`if` where `while` belongs (Unit 5)", carry_run(), planted("if", carry_run)),
    ("the spring's push with no door (Unit 9)", spring_run(), planted("set", spring_run)),
    ("trades handed on together (Unit 17)", box_run(None), box_run("together")),
    ("a value set from its neighbours (fluid)", box_run(None), box_run("set")),
]
for name, honest, faulty in rows:
    print("%-42s honest run passes: %-5s | with the fault: %s" % (name, honest, "CAUGHT" if not faulty else "missed"))
```

```text
a value set, not traded (Unit 3)           honest run passes: True  | with the fault: CAUGHT
`if` where `while` belongs (Unit 5)        honest run passes: True  | with the fault: CAUGHT
the spring's push with no door (Unit 9)    honest run passes: True  | with the fault: CAUGHT
trades handed on together (Unit 17)        honest run passes: True  | with the fault: CAUGHT
a value set from its neighbours (fluid)    honest run passes: True  | with the fault: CAUGHT
```

Each check passes on the honest rule and fails on the planted one. That is what makes its pass worth something.

### The habits

- **Two cuts.** Read every result at two cuts: two grains, two loop sizes, two loads. Units 7 and 14 each found a
  reading that held at one cut and failed at the other.
- **One context is one witness.** Many runs of one model are one witness. A second model, a second chip, or a real
  pond, cup or board, is a second witness (guide 23, #25). The standing of a claim is C/(C + L + D):
  - C is the distinct witnesses it held in;
  - L is the alterations it needed;
  - D is the load of what it rests on.

  When L ≥ C, stop patching and reconfigure.
- **Seal before reading.** Write the kill line, seal it (a hash in an append-only ledger), then read a held-out case
  once. REN's sealed reads killed one of its own claims this way: a liar in the middle of a 7 × 7 grid hid 3 of 6
  boards.
- **Never edit a checker** to make it pass. Change the model or the claim.
- **Say what was tried.** Unit 12 reports a food rule that did not work.

> **WHY DOES THIS WORK?** The pattern applies to the method too. A claim is a pattern with a loaded history: its checks,
> its alterations, what it rests on. Its stability depends on the gradients it meets, which here means the cuts and
> witnesses it has been read at. A claim that needs patching at every new cut has more history than its support, and
> it reconfigures.

### Try It Yourself

A model's books close, its range check passes, and its reading matches the textbook at one grid size. How many
witnesses does it have?

*Answer:* one context, so one witness, read at one cut. Read it at a second grid size, and against a second model or a
real system, before trusting it.

### Practice

1. Write a planted fault for Unit 13's field that its check would catch.
2. What is the standing of a claim with C = 1, L = 2, D = 1? What should happen to it?
3. Why does a sealed kill line have to be written before the read?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
all((honest is True) and (faulty is False) for name, honest, faulty in rows[1:]) and rows[0][2] is False
```
</details>
