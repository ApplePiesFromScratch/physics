# Unit 10: Meeting, momentum handed on

> **BIG QUESTION.** When two bodies collide, a course solves two conservation equations at once. What is the collision
> as a trade?

One move. Some momentum is handed from one body to the other. The total cannot change, because a move cannot change
a total. Whether the meeting also keeps kinetic energy (elastic) or not is decided by how much is handed over.

### Demonstration 1: equal masses swap

```python
from relmech.mech import Line
L = Line(); L.body("a", 0, 1, p=5); L.body("b", 1, 1, p=-2)
before = (L.p("a") + L.p("b"), L.kinetic2())
L.collide("a", "b")
print("momentum a, b:", L.p("a"), L.p("b"), "| total before/after:", before[0], L.p("a") + L.p("b"))
print("2 x kinetic before/after:", before[1], L.kinetic2(), "| books:", L.P.books())
```

```text
momentum a, b: -2 5 | total before/after: 3 3
2 x kinetic before/after: 29 29 | books: True
```

### Demonstration 2: a light body meets a heavy one

```python
M = Line(); M.body("light", 0, 1, p=6); M.body("heavy", 1, 5, p=0)
k0 = M.kinetic2()
M.collide("light", "heavy")
print("light:", M.p("light"), " heavy:", M.p("heavy"), " total:", M.p("light") + M.p("heavy"))
print("2 x kinetic before/after:", k0, M.kinetic2())
```

```text
light: -4  heavy: 10  total: 6
2 x kinetic before/after: 36 36
```

The light body bounces back with −4, and the heavy one moves off with 10. The light body handed 10 to the heavy one,
and that is the one amount that keeps the kinetic reading too: 2 × (mₕ·pₗ − mₗ·pₕ)/(mₗ + mₕ) = 2 × (5·6 − 1·0)/6 = 10.

> **WHY DOES THIS WORK?** Momentum's book is closed by the form of the move, whatever amount is moved. Kinetic energy
> is a reading. Which amount keeps it is one extra condition, and solving it gives the handed amount. Hand over less
> and the meeting is "inelastic": the reading falls, and the difference is warmth, which a fuller model books as
> another quantity.

### Try It Yourself

Bodies of mass 2 and 2 hold momenta 4 and 0. After an elastic meeting?

*Answer:* equal masses swap: 0 and 4.

### Practice

1. Hand over only half the elastic amount in Demonstration 2. Compute both momenta and the kinetic reading.
2. Where would the "lost" kinetic reading go, as a booked quantity?
3. Why can no choice of handed amount break momentum's books?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
(L.p("a"), L.p("b")) == (-2, 5) and before[1] == L.kinetic2()
(M.p("light"), M.p("heavy")) == (-4, 10) and k0 == M.kinetic2()
L.P.books() and M.P.books()
```
</details>
