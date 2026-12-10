# Unit 16: A tube of air, and sound from pushes

> **BIG QUESTION.** A course derives sound from partial derivatives in `t` and `x`. What is sound when air is places
> trading with neighbours?

A tube is a row of places, each holding **stuff** (how much air) and **momentum**. Every change is a trade at a face
between two neighbours:
- **PUSH:** the crowding on both sides of a face pushes them apart. Momentum goes from the left place to the right one,
  by a share of the stuff on both sides. A place feels the difference between its two faces, so even crowding cancels.
- **MOVE:** stuff is carried across a face by the momentum there, from the upwind side, with its share of momentum.
- **DRAG:** neighbours trade momentum by a share of how much they differ.

### Demonstration 1: a puff travels

```python
from relmech.fluid import Fluid
def front(t, margin=20):
    mean = t.s_start // len(t.s)
    xs = [x for x in range(t.W // 2, t.W) if t.s[x] - mean >= margin]
    return max(xs) if xs else None
t = Fluid(120); t.poke(60, 0, ds=400)
fronts = []
for n in range(1, 61):
    t.latch()
    if n % 10 == 0: fronts.append(front(t))
print("the front (last place 20 above the mean), every 10 latches:", fronts)
print("books (stuff, momentum x, momentum y):", t.books(), "| no place empty:", t.in_range())
```

```text
the front (last place 20 above the mean), every 10 latches: [66, 71, 76, 81, 86, 90]
books (stuff, momentum x, momentum y): (True, True, True) | no place empty: True
```

A puff of 400 extra stuff at place 60 sends a front outward at a steady pace. Nothing in the rules says "wave". It is
pushes handed on.

### Demonstration 2: the pace depends on the push

```python
for SH in (3, 2, 1):
    t2 = Fluid(120, SH=SH); t2.poke(60, 0, ds=400)
    for _ in range(60): t2.latch()
    print("push share 1/%d: front at place %s after 60 latches" % (2 ** SH, front(t2)))
```

```text
push share 1/8: front at place 81 after 60 latches
push share 1/4: front at place 90 after 60 latches
push share 1/2: front at place 103 after 60 latches
```

Doubling the push share multiplies the pace by about 1.4 each time: the pace rises as about the square root of the push
share. Sound's speed rises as the square root of a medium's stiffness. The exponents agree, and nobody put that in; the
primitives differ, and the tube is not a model of sound. It is a reading, and the push share is a
STIPULATED choice, so a pace is only a result with its push named.

> **WHY DOES THIS WORK?** A puff crowds its place, the faces round it push outward, the neighbours gain momentum and
> carry stuff on, and the next faces push. Each trade is one take and one give, so stuff and momentum close exactly
> every latch, as whole numbers. The wave is a reading: the front, at a stated margin. It is not stored, and nothing
> holds "the wave".

### Try It Yourself

Read the front with a margin of 50 instead of 20. Does the pace change?

*Answer:* for 20 latches the front is near where the margin of 20 puts it. Then it is gone: the pulse spreads as it
travels, and by latch 30 no place is 50 above the mean. The front exists only at cuts where the pulse rises above the
margin. A reading can vanish without anything in the air ending (checked below).

### Practice

1. Why must a place feel the difference between its two faces, rather than its own crowding?
2. What would happen to the pulse with no DRAG at all?
3. Name the doors in a tube closed at both ends.

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
t.books() == (True, True, True) and t.in_range()
fronts == sorted(fronts) and fronts[-1] > fronts[0]
do paces = []
do for SH in (3, 2, 1):
do     t3 = Fluid(120, SH=SH); t3.poke(60, 0, ds=400)
do     for _ in range(60): t3.latch()
do     paces.append(front(t3) - 60)
paces[0] < paces[1] < paces[2]
do t5 = Fluid(120); t5.poke(60, 0, ds=400); f50 = []
do for n in range(1, 61):
do     t5.latch()
do     if n % 10 == 0: f50.append(front(t5, 50))
f50[0] is not None and f50[2] is None
```
</details>
