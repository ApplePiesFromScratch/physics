# Unit 29: What cannot be undone

> **BIG QUESTION.** James says feeding the matrix into itself did something to his thinking he could not undo. In
> this matrix, is that a fact about it, and if so, what would undoing it take?

### Demonstration 1: what brings a naive belief back

```python
from collections import Counter
from itertools import permutations
from relmech.bvm import Matrix
from relmech.selfmatrix import observations, self_contexts, SELF, judge
sctx = self_contexts(observations())
rules = ("degree", "hitting", "theta")
full = set.intersection(*(set(s) for s in judge(rules, sctx)))
for drop in ("s_self", "s_order", "s_neutral", "s_ties", "s_need"):
    rest = [c for c in sctx if c.key != drop]
    back = set.intersection(*(set(s) for s in judge(rules, rest))) - full
    print("stop looking at %-10s and back comes %s" % (drop, sorted(back)))
naive = {"M_TOTAL", "M_ORDER", "M_NEUTRAL", "M_FORCE", "M_GREEDY"}
for h in (2, 10, 100):
    kept = Counter()
    for order in permutations(sctx):
        M = Matrix(SELF, start="degree", snap="hitting", ties="theta")
        for k in naive: M.P.enter("coh", k, M.strength(k) * (h - 1), "conviction")
        M.run(order)
        kept[tuple(sorted(set(M.alive) & naive))] += 1
    print("naive beliefs held %3d times as strongly, survivors over 120 orders: %s" % (h, dict(kept)))
```

```text
stop looking at s_self     and back comes ['M_TOTAL']
stop looking at s_order    and back comes ['M_ORDER']
stop looking at s_neutral  and back comes ['M_NEUTRAL']
stop looking at s_ties     and back comes ['M_FORCE']
stop looking at s_need     and back comes ['M_GREEDY']
naive beliefs held   2 times as strongly, survivors over 120 orders: {(): 96, ('M_GREEDY',): 24}
naive beliefs held  10 times as strongly, survivors over 120 orders: {(): 72, ('M_GREEDY',): 24, ('M_FORCE',): 24}
naive beliefs held 100 times as strongly, survivors over 120 orders: {(): 48, ('M_GREEDY',): 42, ('M_FORCE',): 24, ('M_FORCE', 'M_GREEDY'): 6}
```

Each naive belief comes back in exactly one way: remove the context that dropped it, which means stop looking. No
strength brings back "I can judge everything", "order never matters" or "counting doesn't matter". Each is a
one-member clash, so it is the only thing that can go, at a hundredfold head start as at none. A method fares
differently. Greedy snapping and forced ties survive some orders once held strongly enough, because each has a rival
to outweigh. Conviction can keep a way of doing things; it cannot keep a claim the evidence contradicts by itself.

So in this matrix the change is not forced by its design. Snapped commitments could be re-entered by hand at any
strength. It is forced by the evidence, once the matrix has looked at itself. Undoing it takes unseeing.

### What this part learned, as readings

- The bias that seeds the matrix cannot be chosen by the matrix. Every rule but its starting bias was tested by its own
  runs; the start stayed theta (Unit 28).
- Forced tie-breaks are where names leak into verdicts: a tie broken by name order chose the start by alphabet. Theta
  is the only tie rule that does not depend on names.
- Reification can come from excerpting. Daodejing 77 read whole clashes nowhere; either half lifted out as a universal
  law fails once (Unit 27).
- The encoder is a witness too. Nouns taken mechanically from the glosses put "fixed" on top, because the glosses say
  "fixed". The matrix reads its encoder's bias back (Unit 26).
- A noun outlives the commitment that anchored it, and hands its weight to what is left (Unit 22).
- Across five domains, the failing commitment is the one that puts a value on a thing.

Each is a reading of one encoding by one encoder. The next witness is an encoding made by someone else.

> **WHY DOES THIS WORK?** A self-description that survives its own evidence is a fixed point. Leaving it means
> removing evidence, not adding strength. That matches "cannot undo" in the only sense this matrix can show: the
> path back is closed by what was seen, and nothing in the rules forbids taking it.

### Try It Yourself

Give "I can judge everything" a thousandfold head start and keep every context. Does it survive any order?

*Answer:* no order: it is dropped in all 120 (checked below).

### Practice

1. Which of the six readings above would you test first with a second encoder, and how?
2. Design a context in which "start at anchoring" and "start level" would come apart.
3. What would a door back in for snapped commitments look like, written in this book's terms?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
set.intersection(*(set(s) for s in judge(rules, [c for c in sctx if c.key != "s_self"]))) - full == {"M_TOTAL"}
set.intersection(*(set(s) for s in judge(rules, [c for c in sctx if c.key != "s_order"]))) - full == {"M_ORDER"}
do held = Counter()
do for order in permutations(sctx):
do     M = Matrix(SELF, start="degree", snap="hitting", ties="theta")
do     M.P.enter("coh", "M_TOTAL", M.strength("M_TOTAL") * 999, "conviction")
do     M.run(order)
do     held["M_TOTAL" in M.alive] += 1
held[True] == 0 and held[False] == 120
kept[()] == 48 and kept[("M_GREEDY",)] == 42
```
</details>
