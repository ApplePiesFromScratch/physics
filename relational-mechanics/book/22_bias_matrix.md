# Unit 22: The bias vector matrix

> **BIG QUESTION.** James describes his own thinking as a bias vector matrix: every pattern's bias is weighted by the
> relational coherence it has accumulated. Can that be built with this book's seven lines, and can it read itself?

Every commitment a model makes is a **biased vector**: a write toward an outcome, like a G in propagation logic. Each
commitment is anchored to nouns. A noun is a strong bias because many commitments anchor it, and each one gives the
others meaning by contrast. The matrix is built from the book's parts:

| Pattern line | In the matrix |
|---|---|
| Places hold quantities | Commitments and nouns each hold whole-number coherence |
| Every change is a transfer or a door | Each round, every node passes half its coherence along its anchors in equal shares. The world feeds a survivor through the door `held`. A clash takes coherence out through `strained` or `snapped` |
| The books close | start + entered = held + left, every round |
| Theta | Two commitments tied for weakest in a clash: no dominant vector, nothing snapped |
| Loaded history | Coherence: what a commitment has kept through the contexts it met |
| Readings at a cut | Survivors, strengths, where clashes sit |

The matrix reads itself. A commitment's strength comes back to it through its nouns, and each noun's strength comes
from every commitment anchoring it. So when a clash drains one commitment, the drain spreads through its nouns to every
other commitment that uses them. This is the recursive patterning James describes: bias weighting bias.

### Demonstration 1: with no clash, strength is how anchored a thing is

```python
from relmech.bvm import Matrix, MODELS, CLASSICAL
M = Matrix(MODELS["classical"])
before = {k: M.strength(k) for k in M.c}
for _ in range(20): M.spread()
print("strengths before and after 20 rounds of spreading, no clashes:")
for k in sorted(M.c): print("  %-3s %4d -> %4d   (%d nouns)" % (k, before[k], M.strength(k), len(M.c[k].nouns)))
print("books:", M.P.books())
```

```text
strengths before and after 20 rounds of spreading, no clashes:
  E    180 ->  180   (3 nouns)
  F    180 ->  180   (3 nouns)
  FM   180 ->  180   (3 nouns)
  G    240 ->  240   (4 nouns)
  I    180 ->  180   (3 nouns)
  K    180 ->  180   (3 nouns)
  L    240 ->  240   (4 nouns)
  M    180 ->  180   (3 nouns)
  NC   180 ->  180   (3 nouns)
  P    180 ->  180   (3 nouns)
  R    240 ->  240   (4 nouns)
  T    240 ->  240   (4 nouns)
books: True
```

Each commitment starts at 60 for each noun it anchors, and nothing moves. Strength proportional to anchoring is the
matrix's own fixed point: every anchor carries the same flow both ways, so the spreading changes nothing. The starting
strengths were not chosen. They are what the matrix settles to when it reads itself.

### Demonstration 2: dead isolators

```python
from relmech.bvm import MODELS
cn = {n for k in MODELS["classical"] for n in k.nouns}
rn = {n for k in MODELS["relational"] for n in k.nouns}
print("anchored only by the classical model:  ", sorted(cn - rn))
print("anchored only by the relational model: ", sorted(rn - cn))
```

```text
anchored only by the classical model:   ['collision', 'context', 'duration', 'form', 'now', 'part', 'property', 'universe']
anchored only by the relational model:  ['cause', 'cut', 'door', 'history', 'latch', 'path', 'place', 'reading', 'relation', 'transfer']
```

In the classical network, "reading", "cut" and "relation" have no anchors at all. A word with no anchors is a dead
isolator. It carries nothing into that network, however often someone says it. "Property" and "now" are dead
isolators in the relational network in the same way. Teaching a term means laying anchors for it.

> **WHY DOES THIS WORK?** A meaning here is never stored on a noun. It is the way the noun's coherence is spread across
> its anchors: shares, not a value. Two networks can share a word and still give it different meaning, because the word's
> anchors differ. Compare "object" in the classical network, anchored by realism, identity, the criteria and momentum,
> with "object" in the relational one, anchored by identity read by a relation.

### Try It Yourself

Drop realism: everything it holds leaves through `snapped`, and its anchors go. Spread 40 rounds. Which commitments
change, and which way?

*Answer:* nobody loses. Realism's nouns ("property", "value", "object", "measurement") keep their coherence and hand
it to whatever still anchors them. Noncontextuality, the other commitment on "property" and "value", inherits most:
180 to 240. The commitments on "object" gain a little, and through "identity" and "time" so do the global now and
one elapsed time. Locality, free choice, relativity and energy share no path with realism and do not move (checked
below). The noun outlives the commitment that anchored it, and passes its weight to what is left.

### Practice

1. Why is the no-clash fixed point proportional to anchoring and not uniform?
2. Name a word that is a dead isolator in your own network but not in a friend's.
3. Which door does a commitment's coherence leave by when a clash drops it?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
all(before[k] == M.strength(k) for k in M.c) and M.P.books()
before["R"] == 240 and before["F"] == 180
"reading" in rn - cn and "property" in cn - rn
do M2 = Matrix(MODELS["classical"])
do b2 = {k: M2.strength(k) for k in M2.c}
do M2.P.leave("coh", "R", M2.strength("R"), "snapped"); M2.alive.discard("R")
do for _ in range(40): M2.spread()
do gained = {k for k in M2.alive if M2.strength(k) > b2[k]}
do still = {k for k in M2.alive if M2.strength(k) == b2[k]}
gained == {"NC", "I", "M", "FM", "K", "G", "T"} and still == {"E", "F", "L", "P"} and M2.strength("NC") == 240 and M2.P.books()
```
</details>
