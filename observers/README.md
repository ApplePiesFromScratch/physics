# observers: what the objects of four interpretations do to the readings

One Mach–Zehnder interferometer, exact: amplitudes are Gaussian integers (pairs of whole numbers), weights |a|² are
whole numbers, shares are fractions; phase is a step (arm 1 multiplied by i^k, k = 0..3), not an angle. A marker can
record the path, and an eraser can make the record unreadable. Four interpretations read the same runs, each with the
objects it names, and each object is replaced by its relational content to see whether any reading moves: James
Pugmire's test of nominal scaffolding.

```
python3 observers.py             # round 2: ALL PASS, plant caught
python3 observers.py --round1    # round 1, as sealed and run (three lines killed; see RESULTS.md)
```

## The readings (balanced splitter; share of detector 0 among runs with one marker reading, k = 0..3)

| setup | U (unitary, Born weights at the end) | Copenhagen, cut at the marker |
|---|---|---|
| S1, no marker | 0, 1/2, 1, 1/2 (fringe) | the same |
| S2, marker records the path | 1/2 at every k, either reading (no fringe) | the same |
| S3, record then eraser | marker 0: 1/2, 1, 1/2, 0; marker 1: 1/2, 0, 1/2, 1 (fringe and anti-fringe) | 1/2 at every k (no fringe) |

## The census: what each named object does

| interpretation | object | where | replaced by its relational content |
|---|---|---|---|
| Copenhagen | an observer collapsing at the detectors | where its users place it | moves nothing: the collapse is the final Born reading |
| Copenhagen | an observer collapsing at an erasable marker | not where its users place it | moves S3: the eraser's fringes vanish, against U |
| Many Worlds | worlds, weighted by \|a\|² | where its users place it (Deutsch, Wallace) | moves nothing: the weight is the amplitude's relation |
| Many Worlds | worlds, counted once each | not where its users place it | moves every unbalanced run: 1/2 against U's 49/625 and 576/625 |
| Rovelli | facts relative to the marker | where its users place it | moves nothing: the facts are U's readings conditioned on the marker's |
| Rovelli | the system the facts are relative to | where its users place it | moves nothing: in the code it is the index of a coordinate of the table, and "relative to it" is conditioning on that coordinate |

At the placements their users make, no named object moves a reading; the readings come from the amplitudes'
weights and the records' correlations. Where a named object does move a reading, the reading disagrees with U and
with the eraser experiments.

Every account here starts from an observer. Copenhagen and Many Worlds presume one and give it work (a collapse, a
branching). Rovelli removes the observer's special status and keeps it as "the system relative to which" a fact
holds: a bearer brought back into an account meant to have none (James Pugmire's reading). In the run nothing needs
it: the record step is a correlation between two coordinates of one table (the marker flips when the path is 1), and
a relative fact is that table conditioned on one coordinate. No step of the run uses an observer, a world or a
system; the setups themselves need only steps and correlations.

The world count grows with every record (one component, then two, then four), and no reading follows it. The
observer's cut can be put anywhere a record can no longer be erased without moving a reading, which is Bell's
"shifty split" as a count.

## What this does not claim

- The interpretations are built to agree on readings; none is shown false here. The test reads which of their named
  objects any step uses.
- Objective-collapse theories (GRW, Penrose) are the case where a collapse is meant to move readings; they are
  rival theories with their own experiments, and are not run here. Bohm's positions are not run either.
- In rigor's rule 12, an object that moves no reading at its users' placement is read by no procedure, so its reading
  is THETA; that is the framework's reading of the census, not a result of the run.

## Kill lines and results

`KILL_LINES.md`, sealed in two rounds before each run; `RESULTS.md`; outputs `out_round1.txt`, `out_round2.txt`.

Prior art: deferred measurement (Nielsen and Chuang); the quantum eraser (Scully and Drühl 1982; Kim et al. 2000;
Walborn et al. 2002); Bell's "shifty split"; the Everettian probability problem and its decision-theoretic answer
(Deutsch 1999; Wallace 2012); relational quantum mechanics (Rovelli 1996).

MIT, Copyright 2026 James Pugmire.
