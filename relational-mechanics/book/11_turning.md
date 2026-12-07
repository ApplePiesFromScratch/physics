# Unit 11: Turning without angles

> **BIG QUESTION.** A course turns things by an angle θ, using sin θ and cos θ: numbers that are not fractions. Can a
> heading be exact?

Yes. A heading is a pair (c, s) of fractions with c·c + s·s = 1 exactly. Every pair of whole numbers P, Q gives one:

c = (Q² − P²)/(Q² + P²),  s = 2PQ/(Q² + P²).

Turning by a heading is multiplying pairs. The result stays on the ring exactly, however many turns are made.

### Demonstration 1: forty turns, still exact

```python
from relmech.turn import heading, compose, turn_point, on_ring
h = heading(1, 2)
print("the heading (1, 2):", h, "on the ring:", on_ring(h))
g = h
for _ in range(40): g = compose(g, h)
print("after 41 turns, on the ring:", on_ring(g), "| digits in its top:", len(str(g[0].numerator)))
pt = (Fraction(3), Fraction(4))
q = turn_point(pt, g)
print("a point at distance 5, turned 41 times, is at distance squared:", q[0] ** 2 + q[1] ** 2)
```

```text
the heading (1, 2): (Fraction(3, 5), Fraction(4, 5)) on the ring: True
after 41 turns, on the ring: True | digits in its top: 29
a point at distance 5, turned 41 times, is at distance squared: 25
```

The fractions grow long, but nothing is lost: the point is still exactly 5 from the centre. A course's floating-point
sine would have drifted.

### Demonstration 2: a ring of headings, landed once

```python
from relmech.network import ring
R = ring(12)
print(len(R), "headings, landed on a 1/128 grid; the first five:", R[:5])
```

```text
48 headings, landed on a 1/128 grid; the first five: [(128, 0), (126, 21), (121, 41), (112, 60), (102, 76)]
```

LACE's walkers use a ring like this. The exact heading is landed on whole 1/128-cell steps once, at the edge, where a
walker moves.

> **WHY DOES THIS WORK?** The pair is a Pythagorean triple divided by its hypotenuse, (Q² − P², 2PQ, Q² + P²). Pairs
> multiply the way rotations compose, and products of points on the ring stay on it. That is a narrow fact about
> fractions, shared with the circle's pattern. It is not a claim that the heading "is" a sine (guide 23, #13).

### Try It Yourself

Which heading does (P, Q) = (1, 1) give, and what turn is it?

*Answer:* c = 0, s = 1: a quarter turn.

### Practice

1. Compose heading(1, 2) with itself. Is the result a heading from whole P, Q?
2. Why must a walker's position be landed on the grid, while its heading need not be?
3. Find a heading close to a twelfth of a turn.

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
on_ring(g) and q[0] ** 2 + q[1] ** 2 == 25
heading(1, 1) == (0, 1)
len(R) == 48
```
</details>
