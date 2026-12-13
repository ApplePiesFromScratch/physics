# observers: kill lines, sealed before any run

One Mach–Zehnder interferometer, exact: amplitudes are Gaussian integers (pairs of whole numbers), splitters
B = (1, i; i, 1) (balanced, scale 2 in |a|²) and C = (3, 4i; 4i, 3) (unbalanced, scale 25). A marker register can
record the path (marker flips on arm 1). An eraser passes the marker through B and sorts the detector counts by the
marker's reading. Setups: S1 no marker; S2 marker records; S3 marker records, then the eraser.

Readings:
- **U**: unitary steps, Born weights |a|² read once at the end (shared by every interpretation; the baseline).
- **Copenhagen, cut at the marker (C_m)**: the marker is the observer; at the record step the state collapses into
  branches by marker reading, carried on separately, weights summed.
- **Copenhagen, cut at the detectors (C_d)**: collapse only at the final reading.
- **Many Worlds, counting (MW_n)**: unitary; at the end each nonzero component is one world, each world counted once.
- **Many Worlds, weighted (MW_w)**: unitary; worlds weighted by |a|².
- **Rovelli (RQM)**: unitary relative to the final reader; the marker's record is a fact relative to the marker,
  read as U's distribution conditioned on the marker's reading.

The scaffolding test: for each object an interpretation names (an observer that collapses, a world, a relative
fact), replace it with its relational content (a record register, a weight, a conditioned table) and see whether
any reading moves.

| line | claim | killed if |
|---|---|---|
| O1 | U gives the textbook shapes: S1 balanced, one detector never fires; S2, the detectors 1:1; S3, fringes inside each marker reading, 1:1 when the readings are pooled | any shape differs |
| O2 | C_d equals U on every reading, in every setup, for both splitters | any reading differs |
| O3 | C_m equals U in S1 and S2, and differs from U in S3 (no fringes inside a marker reading) | it differs in S1 or S2, or matches in S3 |
| O4 | MW_w equals U everywhere; MW_n differs from U somewhere with the unbalanced splitter | MW_w differs anywhere, or MW_n never differs |
| O5 | RQM's tables equal U's conditioned readings everywhere, and RQM names no object beyond the pairs (system, reading) | any table differs |
| O6 | Census: at the placements their users make (cut at the detectors; worlds weighted), no named object moves a reading when replaced by its relational content; where a named object does move a reading (cut at an erasable marker, worlds counted), the reading disagrees with U | a named object moves a reading at its users' placement, or moves one and agrees with U |

Plant: a U that squares before summing (each path's |a|² added, the PROB error of twoways) must fail O1.
Prior art, not claims of this study: deferred measurement (Nielsen and Chuang), the quantum eraser (Scully and
Drühl 1982; Kim et al. 2000; Walborn et al. 2002), Bell's "shifty split", the Everettian probability problem and
its decision-theoretic answer (Deutsch 1999, Wallace 2012), relational quantum mechanics (Rovelli 1996).

## Round 2, sealed after round 1 was killed (see RESULTS.md) and before round 2 ran

A phase step is added: arm 1's amplitude is multiplied by i^k, k in {0, 1, 2, 3}, after the record step (or where it
would be) and before the second splitter. Every reading is taken at all four settings. A conditioned share is the
share of a detector among the runs with one marker reading. Round 1's lines O2, O4, O5 are rerun over all four
settings unchanged in wording.

| line | claim | killed if |
|---|---|---|
| O1b | U, balanced: S1, the share of detector 0 varies with k and is 0 at some k; S2, every conditioned share is 1/2 at every k; S3, for each marker reading the conditioned share of detector 0 varies with k and is 0 at some k, and the pooled shares are 1/2 at every k | any part fails |
| O3b | C_m equals U at every k in S1 and S2; in S3, C_m's conditioned shares are 1/2 at every k, so C_m differs from U at some k | it differs in S1 or S2, or matches U in S3 at every k |
| O6b | the census of round 1, over all four settings | as in O6 |

Plant: unchanged (squaring before summing must fail O1b).
