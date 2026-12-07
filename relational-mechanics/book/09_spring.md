# Unit 9: The spring, and what the steps keep

> **BIG QUESTION.** A spring trades momentum by how far it is stretched. Stepped in whole latches, is energy conserved?

Not the textbook's energy. But something is, exactly, and finding what is the pattern at work: ask what the trades
really keep, instead of assuming.

Each latch, in this order:
1. the spring moves momentum by its stretch, k × stretch, through the door "wall" (the spring's other end is fixed);
2. the body's position moves by its momentum over its mass.

### Demonstration 1: what stays the same

```python
from relmech.mech import Line
m, k = Fraction(3), Fraction(1, 2)
L = Line(); L.body("bob", 5, m); L.spring("bob", "wall@0", k, 0)
textbook, kept = set(), set()
for _ in range(60):
    p, x = L.p("bob"), L.x["bob"]
    textbook.add(p * p / m + k * x * x)              # twice the textbook energy
    kept.add(p * p / m + k * x * x - k * x * p / m)  # the same, less a cross term
    L.latch()
print("different values of the textbook energy over 60 latches:", len(textbook))
print("its smallest and largest:", float(min(textbook)), float(max(textbook)))
print("different values of the kept quantity:", len(kept), "->", kept)
print("momentum books:", L.P.books())
```

```text
different values of the textbook energy over 60 latches: 60
its smallest and largest: 10.38394077000288 15.705125076921565
different values of the kept quantity: 1 -> {Fraction(25, 2)}
momentum books: True
```

The textbook energy wanders in a band. The quantity p²/m + kx² − kxp/m is the same at every one of 60 latches, as an
exact fraction. The cross term kxp/m is the price of stepping in latches: the trade happens at one latch and the
carry at the next. It gets smaller as the spring gets softer against the mass (k/m), which is the step's cut.

### Demonstration 2: the order is part of the rule

```python
L2 = planted("set", lambda: (lambda b: [b.latch() for _ in range(10)] and b)(
    (lambda b: (b.body("bob", 5, m), b.spring("bob", "wall@0", k, 0), b)[2])(Line())))
print("the usual `p -= k*x`, with no door: books", L2.P.books())
```

```text
the usual `p -= k*x`, with no door: books False
```

Writing the spring's push as `p -= k * x`, the usual line, moves the same momentum. But it gives no account of where
the momentum came from, so the books open.

> **WHY DOES THIS WORK?** Momentum first, then position: each trade reads the state the last trade left. That makes
> the latch map one that keeps area in the (x, p) plane, so a quadratic like the one above is kept exactly. The
> textbook energy assumes trades and carries happen together, in a `t` that does not exist here. The pattern did not
> lose energy conservation. It found the relation the trades actually keep.

### Try It Yourself

Swap the order: position first, then the spring. Is p²/m + kx² − kxp/m still kept?

*Answer:* no. With the order swapped, the kept quantity is p²/m + kx² + kxp/m: the cross term's sign flips. Try it by
editing `Line.latch`.

### Practice

1. A second spring is added to the same bob, also to a wall. Write the trades.
2. Why does the cross term shrink when k/m is small?
3. Two bobs joined by a spring: what is booked exactly, and what is a reading?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
do def swapped():
do     p, x, out = Fraction(0), Fraction(5), set()
do     for _ in range(60): out.add(p * p / m + k * x * x + k * x * p / m); x = x + p / m; p = p - k * x
do     return len(out)
len(kept) == 1 and len(textbook) > 1
L.P.books()
L2.P.books() == False
swapped() == 1
```
</details>
