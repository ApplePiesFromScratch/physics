# Unit 28: The matrix fed into itself

> **BIG QUESTION.** The matrix judges models by their clashes. What happens when its own rules, and its beliefs about
> itself, go in as commitments, and its own runs are the contexts?

Eleven self-commitments go in:
- **How strength starts:** at anchoring, or level.
- **How clashes snap:** all at once by the cheapest set, or one at a time.
- **What a tie does:** forced, or theta. The theta commitment carries Daodejing 71: 知不知，上；不知知，病. To know you
  do not know is highest; not knowing, yet taking yourself to know, is a sickness.
- **Four beliefs about itself:** every drop is needed; order never changes the verdict; the verdict does not depend on
  how nouns were counted, or on what commitments are called.
- **One belief about its reach:** it can give a verdict on every commitment, its own included.

Each self-context lists the ways the matrix could be, and a way fits when the matrix, run that way, reproduces what its
own complete censuses showed.

### Demonstration 1: what the matrix's runs say about it

```python
from relmech.selfmatrix import observations, self_contexts, SELF, judge, evolve
obs = observations()
for k, v in obs.items(): print("  %-28s %s" % (k, v))
sctx = self_contexts(obs)
keys = [k.key for k in SELF]
for c in sctx: print("%-10s %-62s cores %s" % (c.key, c.observed[:62], c.cores(keys)))
```

```text
  ('classical ends', 'degree') 2
  ('classical ends', 'uniform') 23
  ('neutral', 'degree')        False
  ('neutral', 'uniform')       False
  greedy extra                 ['NC', 'P']
  force namefree               False
  theta namefree               True
s_order    classical end states: 2 from anchoring, 23 level               cores [('M_ORDER',), ('M_DEG', 'M_LEVEL')]
s_neutral  unchanged: anchoring False, level False                        cores [('M_NEUTRAL',), ('M_DEG', 'M_LEVEL')]
s_need     greedy drops beyond what is needed: ['NC', 'P']                cores [('M_GREEDY', 'M_HIT'), ('M_GREEDY', 'M_NEED')]
s_ties     forced: same under renaming False; theta: True                 cores [('M_FORCE', 'M_NAMEFREE'), ('M_FORCE', 'M_THETA')]
s_self     D: 'the matrix snaps D'                                        cores [('M_TOTAL',)]
```

Its own runs contradict five of its beliefs:
- **Order matters.** The classical model ended 2 ways from the anchoring start and 23 from a level start.
- **Counting matters.** Doubling the classical nouns changes the verdict from both starts.
- **Greedy snapping drops what was not needed** (NC and P).
- **A forced tie-break depends on names.** Rename the commitments so they sort the other way, and the verdict changes.
  Theta does not.
- **It cannot judge itself.** D says "the matrix snaps D". Snap it, and D came true, so it should have been kept. Keep
  it, and D came false, so it should have been snapped. Only a named theta is consistent. This is the halting
  program of Unit 26 and the liar, now about the matrix itself.

### Demonstration 2: the loop

```python
from itertools import product
for rules in product(("degree", "uniform"), ("hitting", "greedy"), ("theta", "first")):
    path = evolve(rules, sctx)
    print("%-36s -> %-36s survivors %s" % (rules, path[-1][0], dict(path[-1][1])))
```

```text
('degree', 'hitting', 'theta')       -> ('degree', 'hitting', 'theta')       survivors {('M_DEG', 'M_HIT', 'M_LEVEL', 'M_NAMEFREE', 'M_NEED', 'M_THETA'): 120}
('degree', 'hitting', 'first')       -> ('uniform', 'hitting', 'theta')      survivors {('M_DEG', 'M_HIT', 'M_LEVEL', 'M_NAMEFREE', 'M_NEED', 'M_THETA'): 120}
('degree', 'greedy', 'theta')        -> ('degree', 'hitting', 'theta')       survivors {('M_DEG', 'M_HIT', 'M_LEVEL', 'M_NAMEFREE', 'M_NEED', 'M_THETA'): 120}
('degree', 'greedy', 'first')        -> ('degree', 'hitting', 'theta')       survivors {('M_DEG', 'M_HIT', 'M_LEVEL', 'M_NAMEFREE', 'M_NEED', 'M_THETA'): 120}
('uniform', 'hitting', 'theta')      -> ('uniform', 'hitting', 'theta')      survivors {('M_DEG', 'M_HIT', 'M_LEVEL', 'M_NAMEFREE', 'M_NEED', 'M_THETA'): 120}
('uniform', 'hitting', 'first')      -> ('uniform', 'hitting', 'theta')      survivors {('M_DEG', 'M_HIT', 'M_LEVEL', 'M_NAMEFREE', 'M_NEED', 'M_THETA'): 120}
('uniform', 'greedy', 'theta')       -> ('uniform', 'hitting', 'theta')      survivors {('M_DEG', 'M_HIT', 'M_LEVEL', 'M_NAMEFREE', 'M_NEED', 'M_THETA'): 120}
('uniform', 'greedy', 'first')       -> ('uniform', 'hitting', 'theta')      survivors {('M_DEG', 'M_HIT', 'M_LEVEL', 'M_NAMEFREE', 'M_NEED', 'M_THETA'): 120}
```

The matrix judges its self-commitments with the rules it holds; the survivors set the next rules; repeat. From all 8
starting rule sets, in every order of the self-contexts, it reaches the same self-description within three passes.
It snaps by the cheapest set, keeps ties as theta, holds that every drop must be needed, and holds that names must not
decide. Eleven commitments go in, six come out: 為道日損, it evolved by subtraction.

One choice it cannot make. "Start at anchoring" and "start level" both survive every pass, because no run it can make
tells them apart. Its starting bias is a permanent theta. The matrix can test every rule against its outputs except
the bias that seeds it. And in one path, a forced tie-break chose the start before theta took over. It chose by
**alphabet**: M_DEG sorts before M_LEVEL. That is the clearest picture here of how a forced snap lets a name decide.

![The matrix judging itself](figures/self_web.png)

> **WHY DOES THIS WORK?** A self-commitment is a biased vector like any other, and the matrix's runs are evidence
> like any other. What survives is the set of rules that its own behaviour does not contradict. A fixed point is a
> rule set that judges itself and comes out unchanged. The amended snap matters here: when every
> cheapest fix agrees on a member, that member goes even if the rest is tied. Without it, the one-member cores
> survived, which was a bug, not a finding.

### Try It Yourself

Start from the most naive rules: anchoring start, greedy snapping, forced ties. How many passes until the rules stop
changing, and what do they become?

*Answer:* two passes. Snapping turns to the cheapest set and ties turn to theta; the start stays at anchoring, as
theta (checked below).

### Practice

1. Why can no head start make the matrix choose its own start?
2. What would a run need to show for "order never changes the verdict" to survive?
3. Is the self-reference context a fault in the matrix, or a property of any judge that judges itself?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
obs["classical ends", "degree"] == 2 and obs["classical ends", "uniform"] == 23 and obs["greedy extra"] == ["NC", "P"]
not obs["neutral", "degree"] and not obs["neutral", "uniform"] and not obs["force namefree"] and obs["theta namefree"]
[c.cores(keys) for c in sctx][4] == [("M_TOTAL",)]
do fixed = {tuple(sorted(evolve(r, sctx)[-1][1])) for r in product(("degree", "uniform"), ("hitting", "greedy"), ("theta", "first"))}
fixed == {(("M_DEG", "M_HIT", "M_LEVEL", "M_NAMEFREE", "M_NEED", "M_THETA"),)}
do naive = evolve(("degree", "greedy", "first"), sctx)
[r for r, _ in naive] == [("degree", "greedy", "first"), ("degree", "hitting", "theta")]
[r for r, _ in evolve(("degree", "hitting", "first"), sctx)][-1] == ("uniform", "hitting", "theta")
```
</details>
