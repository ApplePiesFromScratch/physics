# physics: relational mechanics, two readings of one quantum walk, and the bias matrix

[![check](https://github.com/ApplePiesFromScratch/physics/actions/workflows/check.yml/badge.svg)](https://github.com/ApplePiesFromScratch/physics/actions/workflows/check.yml)

By James Pugmire. Formalised in Lean, Python and C with Claude (Anthropic) as a research peer; see [Authorship](https://github.com/ApplePiesFromScratch/framework/blob/main/AUTHORSHIP.md).

Physics built on James Pugmire's framework: whole numbers and exact fractions, readings and rates, no independent
variable, and θ where a question has nothing to land on. Each part keeps its own README, ledger and checks.

| Folder | What |
|---|---|
| `relational-mechanics/` | the book: 33 units, 134 claims, in eight parts. Change as transfer, carry, turning, pattern, network, field, sharing, evidence and fluid. Parts VI–VIII are the bias vector matrix. |
| `twoways/` | one finite quantum walk, exact in V, read in Schrödinger's order and in the path integral's order, then put on the PL engine. Equal outputs from two types: a state with its generator, and configurations between boundaries. Paths' own shares match the state readings only while no two paths share a boundary slot; both continuum completions breach θ. |
| `observers/` | one interferometer with a which-path record and an eraser, exact, read by Copenhagen, Many Worlds and Rovelli. Each named object is replaced by its relational content: at the placements their users make, none moves a reading; where one does (a collapse at an erasable marker, worlds counted), the reading is wrong. |
| `bias-matrix/` | the bias matrix rebuilt on the PL kernel (`pl/PROCESS.py` copied unchanged): classical vs relational, six domains including the Daodejing in classical Chinese, and the self-loop priced on the kernel's ledger. |

## Checking

Run `sh check.sh` (Python 3; about 12 minutes). CI runs it on every push. Each part's own check is compared with its
recorded verdict; a planted wrong expectation must fail the harness.

| Check | Recorded verdict |
|---|---|
| `relational-mechanics/tools/check.py` | 14 of 14 hold |
| `relational-mechanics/tools/build_book.py --check` | 33 units, 134 claims, 0 failed |
| `twoways/tools/check.py` | PASS |
| `observers/observers.py` | ALL PASS (round 2; round 1 killed by its own design, recorded) |
| `bias-matrix/tools/check.py` | PASS |

Related repositories:
- **framework:** the kernel and the carrier library;
- **PL-LEAN:** the calculus and its backward sweep proved in Lean with no axioms;
- **chip:** the method on microcontrollers;
- **rigor:** the instruments for testing claims.

## Authorship

The model is James Pugmire's: Propagation Logic (V, G, θ and the operator P/G→Q), the rate calculus with no
independent variable, de-reification, the error mechanics, relational mechanics and the useful pattern, and the
pedagogy. He built the logic and the calculus first, as an independent researcher. The formalisation in Lean, Python
and C was built with Claude (Anthropic) as a research peer: James set the rules, saw where a frame was wrong before
it was computed, and caught the reifications Claude's defaults kept reintroducing; Claude carried the frame into code
and ran the checks. The planted faults, sealed kill lines and audits here are his method for catching those errors. Full statement: [AUTHORSHIP.md](https://github.com/ApplePiesFromScratch/framework/blob/main/AUTHORSHIP.md).

MIT (see LICENSE). Each folder keeps the licence it came with.
