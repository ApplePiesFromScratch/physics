# Unit 31: The alphabet emerges, and the map at its door

> **BIG QUESTION.** Unit 23 handed the operations an alphabet, V3, and watched product leak. James's order runs the other
> way: V, G and theta emerge from the bias matrix. What alphabet does an operation hold, if nobody hands it one?

### Demonstration 1: an alphabet as what an operation holds stable

```python
from fractions import Fraction
from relmech.evolve import OPS, generate
seed = [Fraction(0), Fraction(1, 2), Fraction(1)]
for name, op in OPS.items():
    stop, sizes = generate(op, seed)
    print("%-12s %s   sizes %s" % (name, "holds the seed at round %d" % stop if stop is not None else "still growing at round 10: theta at this cut", sizes))
```

```text
product      still growing at round 10: theta at this cut   sizes [3, 4, 6, 10, 18, 34, 66, 130, 258, 514, 1026]
min          holds the seed at round 0   sizes [3]
max          holds the seed at round 0   sizes [3]
lukasiewicz  holds the seed at round 0   sizes [3]
average      still growing at round 10: theta at this cut   sizes [3, 5, 9, 17, 33, 65, 129, 257, 513, 1025, 2049]
```

From the same three seeds, min, max and the Łukasiewicz AND (the larger of 0 and a + b − 1) add nothing: the seed is
already their alphabet. Product and the average keep writing new values every round, 1,026 and 2,049 of them by round
10, and never settle. For them, no finite alphabet emerges from this seed. The reading is theta, at the cut of ten
rounds. Unit 23's leak was product failing to hold a set it had been handed; here it is product never forming one.

### Demonstration 2: the map at its door, its start in its rule

The matrix is a map. It takes commitments written in its alphabet and writes outputs in its alphabet, or theta. Two
changes follow from that. A sentence about the map's own output, "the map snaps D", is not written in that alphabet,
so it can be refused at the door. And the start is part of the map's rule: a different start is a different map, not
an output of this one.

```python
from relmech.selfmatrix import observations
from relmech.evolve import evolve_map, triple, door_context, SELF_G
obs = observations()
print("cores at the door:", door_context().cores([k.key for k in SELF_G]))
reads = {}
for start in ("degree", "uniform"):
    path = evolve_map(start, obs)
    reads[start] = triple(start, path, obs)
    print("start %-8s passes %d   V %s   G %s   theta %s" % (start, len(path), *reads[start]))
```

```text
cores at the door: [('M_TOTAL',)]
start degree   passes 2   V ['M_HIT', 'M_MAP', 'M_NAMEFREE', 'M_NEED', 'M_THETA']   G ('degree', 'hitting', 'theta')   theta []
start uniform  passes 2   V ['M_HIT', 'M_MAP', 'M_NAMEFREE', 'M_NEED', 'M_THETA']   G ('uniform', 'hitting', 'theta')   theta []
```

The reified belief, "I give a verdict on everything", is a one-member clash and goes. The operational one, "every
commitment written in my alphabet gets an output in it, or theta; anything else is refused at the door", meets no clash.
Each start's map reaches a fixed point in two passes, and both read off the same V: the cheapest-set snap, theta ties,
every drop needed, names don't decide, and the door. Theta is empty. The open start of Unit 28 was an artifact of
asking a map to output its own rule.

> **WHY DOES THIS WORK?** V, G and theta are readings of one process at its fixed point. V is what holds, G how it moves,
> theta where no dominant vector forms. Handing an operation its alphabet, or making the map judge its own definition,
> each put a bare particular where a reading belonged. James's correction (judging is an operation, stable only in the
> alphabet it runs in) removed both.

### Try It Yourself

Seed product with {0, 1} instead. Does an alphabet emerge?

*Answer:* yes, at round 0: products of 0 and 1 are 0 and 1. Product's alphabet depends on its seed. That is why product
and min looked identical on two letters (checked below).

### Practice

1. Which seed would make the average hold stable?
2. Why is the door a refusal, not a clash?
3. Read off (V, G, theta) for LACE: what holds, how it moves, where it refuses.

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
[generate(OPS[n], seed)[0] for n in ("min", "max", "lukasiewicz")] == [0, 0, 0]
generate(OPS["product"], seed)[0] is None and generate(OPS["average"], seed)[0] is None
generate(OPS["product"], seed)[1][-1] == 1026 and generate(OPS["average"], seed)[1][-1] == 2049
door_context().cores([k.key for k in SELF_G]) == [("M_TOTAL",)]
reads["degree"][0] == reads["uniform"][0] == ["M_HIT", "M_MAP", "M_NAMEFREE", "M_NEED", "M_THETA"]
reads["degree"][2] == [] and reads["uniform"][2] == []
generate(OPS["product"], [Fraction(0), Fraction(1)])[0] == 0
```
</details>
