# Unit 15: Evidence, not promises

> **BIG QUESTION.** Messages go home by whichever way looks cheapest. One way lies: it claims to be next to the home,
> takes every message, and delivers none. How would the sender ever know?

Not by waiting for a failure. The liar's link takes every frame, so no send ever fails. A model that treats "no failure
heard" as "delivered" holds a hidden boolean, a promise that never breaks, and trusts the liar for ever. The evidence
has to come from the far end: does an answer come back along this way?

Each way gets a **reach** reading:
- **laid** by an answer that came back through it;
- **halved** by silence where an answer was due;
- **fading** back to "unknown" (theta), not to true and not to false.

A way below theta costs more, in proportion.

### Demonstration 1: the boolean, and the reading

```python
from relmech.evidence import Ways
for mode in ("boolean", "reading"):
    v = Ways(mode)
    books = all(v.latch() is not None and v.books() for _ in range(200))
    print("%-8s delivered %3d  swallowed %3d  messages by way %s  books %s" % (mode, v.delivered, v.swallowed, v.by, books))
```

```text
boolean  delivered   0  swallowed 200  messages by way [200, 0, 0]  books True
reading  delivered 199  swallowed   1  messages by way [1, 199, 0]  books True
```

The boolean sends all 200 to the liar. The reading tries the liar once, hears silence where an answer was due, and the
liar's way now costs more than an honest one. From then on, messages go by way 1 and are answered, which keeps that
way's reading laid.

### Demonstration 2: what a fading reading does that a bar would not

```python
v = Ways("reading")
for _ in range(200): v.latch()
print("reach of each way after 200 latches:", v.reach, "(theta, 'unknown', is", v.THETA, ")")
```

```text
reach of each way after 200 latches: [11772, 62190, 12000] (theta, 'unknown', is 12000 )
```

The liar's reading climbs back toward "unknown" while it goes untried. So in time it is tried again, and if it has
stopped lying, it can earn trust back. A permanent bar would be another boolean.

> **WHY DOES THIS WORK?** A promise that is never tested reads as kept: that is the unbroken promise, the hidden boolean
> in a foundation (found the same way in the Bedrock audit). A reading laid only by evidence, cut by contrary evidence
> and faded otherwise keeps three conditions apart that a boolean merges: shown to work, shown not to work, and not
> shown. In REN this one change took the boards behind a lying board from 0 of 12 reachable to 17 of 18.

### Try It Yourself

Make the honest ways lose every tenth answer. Does the reading still avoid the liar?

*Answer:* yes. A lost answer halves an honest way's reading once, but the next answers lay it back up. The liar is
silent every time.

### Practice

1. Which earlier unit's books does this resemble, and which quantity is the "reach" a reading of?
2. Why must silence count only where an answer was due?
3. In REN, a liar in the middle of a 7 × 7 grid still hid 3 of 6 boards (sealed read A2). Suggest why.

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
Ways("boolean").__class__ is Ways
do vb, vr = Ways("boolean"), Ways("reading")
do [(vb.latch(), vr.latch()) for _ in range(200)]
vb.delivered == 0 and vr.delivered >= 195
vb.books() and vr.books()
do vl = Ways("reading", lose_every=10)
do [vl.latch() for _ in range(200)]
vl.delivered >= 195
```
</details>
