# Unit 7: Loaded history, drag and reconfiguring

> **BIG QUESTION.** Why do some patterns spread fast and others stall, and what happens when a pattern carries more
> history than its surroundings can support?

This is the useful pattern itself. A pattern takes from a shared field into its **loaded history** (L). Its demand on
the field is set by that history. The simplest goes fastest. Where patterns share places they meet each other's
history as **drag**. Past a stability boundary (THETA) a pattern **reconfigures**: it keeps a core and vents the rest.
Each service it vents some simplicity back.

### Demonstration 1: a light pattern and a heavy one, apart

```python
from relmech.pattern import Flux
f = Flux(400)
simple = f.add("simple", 2, {0, 1}, 2, 1, 2)      # C=2, cells {0,1}, takes 2, vents half its history each time
heavy = f.add("heavy", 2, {2, 3}, 3, 0, 1)        # takes 3, never vents
held = all(f.latch() is not None and f.books() for _ in range(500))
print("served: simple", simple.served, "heavy", heavy.served, "| heavy reconfigured", heavy.reconfigs, "times")
print("books (field + every L = 400) on every latch:", held)
```

```text
served: simple 413 heavy 87 | heavy reconfigured 7 times
books (field + every L = 400) on every latch: True
```

### Demonstration 2: the same two, sharing one place

```python
g = Flux(400)
s2 = g.add("simple", 2, {0, 1}, 2, 1, 2)
h2 = g.add("heavy", 2, {1, 2}, 3, 0, 1)
held2 = all(g.latch() is not None and g.books() for _ in range(500))
print("served: simple", s2.served, "heavy", h2.served, "| books:", held2)
```

```text
served: simple 257 heavy 243 | books: True
```

The simple pattern did not change. Its context did: sharing place 1, it now meets the heavy one's history as drag. A
reading like "the simple pattern is served most" held at one cut (apart) and not at the other (sharing). It belongs to
the cut as much as to the patterns.

> **WHY DOES THIS WORK?** Each service moves a pattern's next turn on by (C + L + D)/C. A pattern with little history
> and little drag comes round again soon, and one with more comes round later. So propagation goes at C/(C + L + D)
> without any rule saying "light goes first" (UP3). Drag is computed from contact each latch, never declared (UP4).
> Reconfiguring (UP5) keeps a pattern from piling history past what the field can support. The vented part goes back
> to the field, and the books never open.

### Try It Yourself

In Demonstration 1, the heavy pattern never vents. Why does its loaded history stay bounded anyway?

*Answer:* past THETA (40) it reconfigures, keeping 4/16 of L and venting the rest to the field. Its history is bounded
by its stability boundary, not by any rule about weight.

### Practice

1. In your own words: why does the simplest pattern propagate fastest here?
2. What would make the two patterns stop meeting as drag?
3. James's text: "When complexity demands exceed available gradients patterns reconfigure." Which line of
   `pattern.py` is that sentence?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
held and held2
simple.served > heavy.served
heavy.reconfigs > 0 and heavy.L <= f.THETA
s2.served < simple.served
```
</details>
