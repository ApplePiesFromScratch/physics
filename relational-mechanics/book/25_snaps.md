# Unit 25: Snaps, history, and head starts

> **BIG QUESTION.** A clash has to be resolved. Which commitment goes, and does the answer depend on the order in
> which a model met its clashes?

In each context the matrix drops the cheapest set of commitments that breaks every clash at once, cheapest meaning
least coherence held. What survives is the dominant vector, and it looks like *the* answer. If two cheapest sets tie,
there is no dominant vector: theta, nothing dropped, and the clash stays open. Then the matrix feeds the survivors,
strains everything caught in a clash, and spreads.

To see what history does, each run meets the seven contexts in one order, and the census runs every order: 5,040.

### Demonstration 1: the classical model alone

```python
from relmech.bvm import contexts, census
ctxs = contexts()
for c in ctxs:
    for k in c.kinds: k.decide()
for start in ("degree", "uniform"):
    surv, snaps, theta, books, logs = census("classical", ctxs, start=start)
    print("start=%s: %d different end states over 5040 orders; books every latch: %s" % (start, len(surv), books))
    for s, n in surv.most_common(4): print("   %4d orders end as %s" % (n, s))
    print("   dropped:", dict(snaps.most_common()), "| theta:", dict(theta))
```

```text
start=degree: 2 different end states over 5040 orders; books every latch: True
   4588 orders end as ('FM', 'G', 'I', 'K', 'L', 'M', 'R')
    452 orders end as ('FM', 'G', 'K', 'L', 'M', 'R')
   dropped: {'F': 5040, 'NC': 5040, 'P': 5040, 'T': 5040, 'E': 5040, 'I': 452} | theta: {'theseus': 4588}
start=uniform: 23 different end states over 5040 orders; books every latch: True
   1059 orders end as ('FM', 'G', 'I', 'K', 'L', 'M', 'R')
    901 orders end as ('FM', 'I', 'K', 'L', 'M', 'P', 'R')
    416 orders end as ('FM', 'G', 'I', 'K', 'L', 'M', 'P', 'R')
    395 orders end as ('F', 'FM', 'G', 'I', 'K', 'L', 'M', 'NC')
   dropped: {'T': 5040, 'E': 5040, 'NC': 3720, 'F': 3404, 'P': 2303, 'G': 2006, 'I': 912, 'R': 864} | theta: {'bell': 772, 'theseus': 4128, 'simultaneity': 731, 'pm': 720}
```

Started at its own fixed point, where strength follows anchoring, the classical model resolves its paradoxes the
same way in almost every order:
- it keeps realism and drops free choice, which is superdeterminism;
- it drops noncontextuality, so values become contextual;
- it drops the relativity principle, leaving a preferred frame.

The Ship of Theseus stays open in 4,588 orders: intrinsic identity and the two criteria are equally anchored, so no
vector dominates. That is the state of that debate.

Started level, with every commitment equal, the same evidence gives 23 different end states. In Bell's clash,
realism is dropped in 864 orders, giving values as readings, the Copenhagen and relational family. Free choice is
dropped in 3,404, giving superdeterminism. Bell's clash stays open, theta, in 772. Those are interpretations of
quantum mechanics: the same clash, snapped by a different history. One is missing: locality is never dropped, so
the Bohmian choice never wins here. Spreading pulls every commitment back toward its anchoring, and locality anchors
four nouns where free choice anchors three. That is a reading of this encoding, not of physics.

### Demonstration 2: a drain spreads through a noun

```python
from collections import Counter
from relmech.bvm import Matrix, MODELS
from itertools import permutations
tally = Counter()
for order in permutations(ctxs):
    M = Matrix(MODELS["classical"]).run(order)
    pos = {e["context"]: i for i, e in enumerate(M.log)}
    time_first = pos["twins"] < pos["theseus"] or pos["simultaneity"] < pos["theseus"]
    tally[(any("I" in e["snapped"] for e in M.log), time_first)] += 1
print("intrinsic identity dropped, with a time context met before the ship:   ", tally[(True, True)], "of", tally[(True, True)] + tally[(False, True)])
print("intrinsic identity dropped, with no time context met before the ship:  ", tally[(True, False)], "of", tally[(True, False)] + tally[(False, False)])
```

```text
intrinsic identity dropped, with a time context met before the ship:    446 of 3360
intrinsic identity dropped, with no time context met before the ship:   6 of 1680
```

Intrinsic identity anchors "time". When the twins or simultaneity come first, their clashes strain the time
commitments, "time" loses coherence, and identity weakens with it. It is then dropped at the ship in 446 of 3,360
such orders, against 6 of 1,680 otherwise. Nothing in the ship's context changed. Its history did.

### Demonstration 3: two models, and a head start

```python
surv, snaps, theta, books, logs = census("joint", ctxs)
print("joint: %d end state over 5040 orders: %s" % (len(surv), list(surv)[0]))
print("   dropped:", dict(snaps.most_common()))
g, gs, _, _, _ = census("joint", ctxs, snap="greedy")
print("greedy snapping, one core at a time, also drops:", sorted(set(gs) - set(snaps)))
for h in (3, 6):
    s, _, _, _, _ = census("joint", ctxs, head={"classical": h})
    print("classical head start x%d: realism survives in %d of 5040 orders; intrinsic identity in %d" % (
        h, sum(n for k, n in s.items() if "R" in k), sum(n for k, n in s.items() if "I" in k)))
```

```text
joint: 1 end state over 5040 orders: ('B', 'F', 'FM', 'K', 'L', 'M', 'NC', 'P', 'RI', 'RO', 'RV', 'TL')
   dropped: {'R': 5040, 'G': 5040, 'T': 5040, 'I': 5040, 'E': 5040}
greedy snapping, one core at a time, also drops: ['NC', 'P']
classical head start x3: realism survives in 720 of 5040 orders; intrinsic identity in 0
classical head start x6: realism survives in 2040 of 5040 orders; intrinsic identity in 0
```

Together, the two models end the same way in every order, and from either start. Realism, the global now, one elapsed
time, intrinsic identity and global energy are dropped. Everything else from the classical side survives beside the
relational model: momentum, the criteria, noncontextuality, locality, free choice, the relativity principle. The
classical model is not replaced wholesale. The commitments that cross nothing remain as a subsystem, valid where
readings do not depend on their cut, as in the collision. What falls is exactly where an internal paradox meets a
cross-model clash.

Snapping one core at a time also throws out the relativity principle in every order, and noncontextuality in half
of them, though nothing required either. Patching each paradox separately costs more than resolving the context at
once.

Realism needs a threefold head start to survive at all, and only in 720 orders. A sixfold start saves it in 2,040.
Intrinsic identity is never saved at sixfold: it sits in two cores at the ship, and dropping it alone is always the
cheapest fix.

> **WHY DOES THIS WORK?** A snap keeps the dominant vectors, so the resolution of a clash is decided by accumulated
> coherence: loaded history, not the clash itself. With no bias at all there is no dominant vector, and the clash
> stays theta. Strain spreads through shared nouns, so a model's answer to one question depends on which questions it
> met first. When a model describes another, the commitments that cross nothing nest as a subsystem; the ones at the
> crossings are replaced. Two cautions. The snap rule was amended after the first census, because snapping one core at
> a time over-dropped; both rules are shown here. And the uniform-start kill line failed as written: one-member cores
> cannot tie.

### Try It Yourself

With no bias, every commitment level, which clashing classical commitment is dropped least often over the 5,040 orders?

*Answer:* realism: 864 orders, fewer than intrinsic identity's 912 and far fewer than free choice's 3,404 (checked
below). It anchors the most nouns, so it draws the most coherence back through them.

### Practice

1. Why does a single-member core, like one elapsed time, never end in theta?
2. Give a context order in which the classical model keeps the relativity principle.
3. What would it take, in this matrix, for the relational model to drop "values are readings"?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
do sc, sn, th, bk, _ = census("classical", ctxs)
len(sc) == 2 and sn["F"] == 5040 and sn["NC"] == 5040 and sn["P"] == 5040 and th["theseus"] == 4588 and bk
do uc, un, _, _, _ = census("classical", ctxs, start="uniform")
len(uc) == 23 and un["R"] == 864 and un["I"] == 912 and un["F"] == 3404
min(un[k] for k in ("R", "I", "F", "NC", "P", "G")) == un["R"]
tally[(True, True)] == 446 and tally[(True, False)] == 6
len(surv) == 1 and set(snaps) == {"R", "G", "T", "I", "E"} and books
sorted(set(gs) - set(snaps)) == ["NC", "P"] and gs["P"] == 5040 and gs["NC"] == 2520
un["L"] == 0
```
</details>
