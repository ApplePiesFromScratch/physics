# Unit 13: One field, descended by all

> **BIG QUESTION.** How do many walkers find their way to one place without a map, a plan or anyone in charge?

A **field**. From the goal, a reading floods outward one ring each round: each place reads one more than its least
neighbour. Every walker just steps to the neighbour that reads least. The field is HIGH NOON's distance map and REN's
cost to home. It is a gradient made by the places themselves, and anything that changes the places changes it.

### Demonstration 1: a straight way, then a wall

```python
from relmech.field import flood, descend
W, H, goal, start = 20, 10, (19, 5), (0, 5)
d = flood(W, H, set(), goal)
p1 = descend(W, H, d, start)
wall = {(10, y) for y in range(0, 9)}            # a wall with one gap, at the bottom
d2 = flood(W, H, wall, goal)
p2 = descend(W, H, d2, start)
print("steps to the goal, open ground:", len(p1) - 1, "| with the wall:", len(p2) - 1, "| ends at the goal:", p2[-1] == goal)
print("the walk passes the gap at:", [pt for pt in p2 if pt[0] == 10])
```

```text
steps to the goal, open ground: 19 | with the wall: 27 | ends at the goal: True
the walk passes the gap at: [(10, 9)]
```

Nobody told the walker where the gap was. The flood went round the wall, and the walker followed the reading down.

### Demonstration 2: the field, drawn

```python
for y in range(H):
    print(" ".join("##" if (x, y) in wall else "%2d" % min(d2[y * W + x], 99) for x in range(W)))
```

```text
32 31 30 29 28 27 26 25 24 23 ## 13 12 11 10  9  8  7  6  5
31 30 29 28 27 26 25 24 23 22 ## 12 11 10  9  8  7  6  5  4
30 29 28 27 26 25 24 23 22 21 ## 11 10  9  8  7  6  5  4  3
29 28 27 26 25 24 23 22 21 20 ## 10  9  8  7  6  5  4  3  2
28 27 26 25 24 23 22 21 20 19 ##  9  8  7  6  5  4  3  2  1
27 26 25 24 23 22 21 20 19 18 ##  8  7  6  5  4  3  2  1  0
26 25 24 23 22 21 20 19 18 17 ##  9  8  7  6  5  4  3  2  1
25 24 23 22 21 20 19 18 17 16 ## 10  9  8  7  6  5  4  3  2
24 23 22 21 20 19 18 17 16 15 ## 11 10  9  8  7  6  5  4  3
23 22 21 20 19 18 17 16 15 14 13 12 11 10  9  8  7  6  5  4
```

> **WHY DOES THIS WORK?** The flood is the useful pattern's simplest case. The readings are a loaded history of how far
> the goal's influence has spread. Each walker's choice is a comparison among neighbours, never a stored route. When a
> wall appears, only the flood re-runs, and every walker's next step changes with it. REN uses the same thing over the
> radio: its beacons carry each board's cost, and every frame for the home goes downhill.

### Try It Yourself

Close the gap (the wall now runs the full height). What does the walker do?

*Answer:* the flood never reaches its side, so its reading stays at the "unreached" value, and it has no way down. That
is a named refusal, not a wrong path. In REN, a board in that state counts "no way" and waits.

### Practice

1. Two goals: how does the flood decide which a walker reaches?
2. Why does REN rebuild its field from beacons instead of storing routes?
3. Make the cost of crossing some places 3 instead of 1. What changes in the flood?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
len(p1) - 1 == 19 and len(p2) - 1 == 27 and p2[-1] == goal
any(pt == (10, 9) for pt in p2)
```
</details>
