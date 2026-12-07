# Unit 8: Momentum held, position carried

> **BIG QUESTION.** A course writes velocity as dx/dt. With no `t`, what is motion?

Momentum is what a body holds, in a place of its own, and it is booked. Position is what that momentum carries: each
latch a body's position moves by its momentum compared with its mass. That comparison is a rate, momentum against
mass, not a property of either. Position is not booked. It is the loaded history of the body's motion, added up latch
by latch.

### Demonstration 1: a body coasting

```python
from relmech.mech import Line
L = Line()
L.body("cart", 0, 4, p=6)               # at place 0, mass 4, momentum 6
for _ in range(5): L.latch()
print("position after 5 latches:", L.x["cart"], "| momentum:", L.p("cart"), "| books:", L.P.books())
```

```text
position after 5 latches: 15/2 | momentum: 6 | books: True
```

Six units of momentum against four of mass is a rate of 3/2 places a latch, so 15/2 after five latches, exactly.

### Demonstration 2: a push through a door

```python
L.P.enter("mom", "cart", -6, "hand")    # a hand takes the momentum out, through a counted door
for _ in range(3): L.latch()
print("position:", L.x["cart"], "| momentum:", L.p("cart"), "| hand gave:", L.P.entered["mom"]["hand"], "| books:", L.P.books())
```

```text
position: 15/2 | momentum: 0 | hand gave: -6 | books: True
```

The cart stops where it was, because its momentum went to the hand. Nothing was set. A force here is just a door
through which momentum passes, counted.

> **WHY DOES THIS WORK?** In the usual story, momentum is mass × velocity and velocity is primary. Here the order is
> inverted, as in James's notes: rates before states. The held quantity is the one that is traded (momentum), and the
> state (position) is a cut through those trades. That is why momentum's books can close exactly while position needs
> no books at all.

### Try It Yourself

A body of mass 3 holds momentum −2. Where is it after 6 latches, starting at 5?

*Answer:* it moves −2/3 a latch, so 5 + 6 × (−2/3) = 1.

### Practice

1. Two carts, masses 1 and 3, each hold momentum 3. Which travels further in a latch, and by how much?
2. Why is position not booked, when momentum is?
3. A rocket pushes its exhaust backwards. Write the trade.

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
L.x["cart"] == Fraction(15, 2) and L.p("cart") == 0
L.P.books()
```
</details>
