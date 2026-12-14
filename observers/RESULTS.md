# observers: results

## Round 1 (kill lines sealed at adc2c8f), as run

`out_round1.txt` holds the output. O2, O4 and O5 held. **O1, O3 and O6 were killed.**

The cause is the kill lines' design, not the physics. With the eraser sending the marker through B, the one phase
setting of the run sits at the middle of the fringe: every conditioned share is 1/2. A fringe is a variation of the
conditioned share across phase settings, and the sealed test looked for a zero at one setting. The kill lines
confused the two. They stand as killed; round 2 is sealed separately before it runs.

## Round 2 (kill lines sealed at 8a12d63), as run

`out_round2.txt`. **Every line held:** O1b, O2, O3b, O4, O5, O6b, and the plant (squaring before summing) failed
O1b as required. Round 1 still reproduces byte for byte with `--round1`.

- U shows the fringe with no marker, none with the record, and fringe and anti-fringe inside the two marker readings
  behind the eraser, with the pooled shares 1/2 at every setting.
- A collapse at the marker leaves the eraser's conditioned shares at 1/2 at every setting.
- Counted worlds move every unbalanced run; weighted worlds, a collapse at the detectors and Rovelli's relative facts
  move nothing.
