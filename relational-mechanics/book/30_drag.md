# Unit 30: Drag, and the matrix's own reification

> **BIG QUESTION.** The matrix has treated anchoring as strength: the more nouns a commitment anchors, the stronger it
> starts. James's pattern says the opposite of complexity: it carries load, and the simplest propagates fastest. Was
> "anchoring is strength" a reification inside the engine?

**Relational drag** goes in as a door. Every round, each live commitment pays a fixed amount per anchor, out through
`drag`. A commitment that anchors four nouns pays twice what one anchoring two pays. The books still close: drag is
counted.

### Demonstration 1: "strength follows anchoring", read at two cuts

```python
from relmech.bvm import Matrix, MODELS
for drag in (0, 2):
    M = Matrix(MODELS["classical"], start="uniform", drag=drag)
    for _ in range(200): M.spread(); M.pay_drag()
    print("drag %d after 200 rounds, no clashes:" % drag, {k: M.strength(k) for k in sorted(M.c)}, "books", M.P.books())
```

```text
drag 0 after 200 rounds, no clashes: {'E': 480, 'F': 413, 'FM': 318, 'G': 431, 'I': 323, 'K': 318, 'L': 550, 'M': 318, 'NC': 318, 'P': 480, 'R': 425, 'T': 431} books True
drag 2 after 200 rounds, no clashes: {'E': 0, 'F': 0, 'FM': 0, 'G': 0, 'I': 0, 'K': 0, 'L': 0, 'M': 0, 'NC': 0, 'P': 0, 'R': 0, 'T': 0} books True
```

From a level start with no drag, strength does not follow anchoring. Locality, anchoring four nouns, holds 550, while
realism, also anchoring four, holds 425. Spreading evens coherence out only *within* a connected web of shared nouns.
Separate webs keep what they started with, so across webs, strength follows history, not anchoring. With drag and
nothing feeding the commitments, everything drains to 0. The kill line expected anchoring to hold without drag and
fail with it; both halves failed. The engine's founding assumption was a reading at one cut: one
connected web, started where anchoring puts it.

### Demonstration 2: drag in the census

```python
from collections import Counter
from itertools import permutations
from relmech.bvm import contexts
ctxs = contexts()
for c in ctxs:
    for k in c.kinds: k.decide()
rows = {}
for drag in (0, 1, 2):
    ends, snaps = Counter(), Counter()
    for o in permutations(ctxs):
        M = Matrix(MODELS["classical"], start="uniform", drag=drag).run(o)
        ends[tuple(sorted(M.alive))] += 1
        for e in M.log: snaps.update(e["snapped"])
    rows[drag] = (len(ends), snaps["R"], snaps["F"])
    print("classical, level start, drag %d: %2d end states; realism dropped in %4d orders, free choice in %4d" % (drag, *rows[drag]))
jd = {d: {tuple(sorted(Matrix(MODELS["joint"], drag=d).run(o).alive)) for o in permutations(ctxs)} for d in (0, 2)}
print("joint model, drag 0 and 2, end states:", [len(v) for v in jd.values()], "same:", jd[0] == jd[2])
```

```text
classical, level start, drag 0: 23 end states; realism dropped in  864 orders, free choice in 3404
classical, level start, drag 1: 21 end states; realism dropped in 1474 orders, free choice in 2688
classical, level start, drag 2: 17 end states; realism dropped in 2212 orders, free choice in 2068
joint model, drag 0 and 2, end states: [1, 1] same: True
```

Drag narrows the classical zoo from 23 end states to 17. It changes which commitment goes: realism anchors the most
nouns, carries the most load, and is dropped in 2,212 orders at drag 2 against 864 without. Free choice, lighter, is
dropped less. When complexity costs, the heavy commitment goes first. The joint model does not move at any drag. That
makes a second G under which Unit 25's joint result holds, though it is still the same encoding.

> **WHY DOES THIS WORK?** Drag is the pattern's relational drag, written as a door. It turns strength into what a
> commitment holds after paying for its own complexity, which is closer to "the simplest, most relationally coherent
> patterning propagates fastest". It does not make the matrix prefer the relational model; that came from the clashes.
> It changes how the classical model resolves its clashes among themselves.

### Try It Yourself

At drag 1, how many end states does the classical model reach from a level start?

*Answer:* 21, between the 23 with no drag and the 17 at drag 2 (checked below).

### Practice

1. Why does drag with no feed drain every commitment to zero, and what does that say about a pattern with no context
   feeding it?
2. Which classical commitment would you expect drag to protect, and why?
3. Write drag as a book: what enters, what leaves, what is held.

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
rows[0][0] == 23 and rows[2][0] == 17 and rows[0][1] == 864 and rows[2][1] == 2212 and rows[2][2] < rows[0][2]
rows[1][0] == 21
jd[0] == jd[2] and len(jd[0]) == 1
do M0 = Matrix(MODELS["classical"], start="uniform")
do for _ in range(200): M0.spread()
M0.strength("L") == 550 and M0.strength("R") == 425 and M0.P.books()
```
</details>
