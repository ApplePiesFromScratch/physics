# physics: relational mechanics, two readings of one quantum walk, and the bias matrix

[![check](https://github.com/ApplePiesFromScratch/physics/actions/workflows/check.yml/badge.svg)](https://github.com/ApplePiesFromScratch/physics/actions/workflows/check.yml)

Physics built on James Pugmire's framework: whole numbers and exact fractions, readings and rates, no independent
variable, and θ where a question has nothing to land on. Each part keeps its own README, ledger and checks.

| Folder | What |
|---|---|
| `relational-mechanics/` | the book: 33 units, 134 claims, in eight parts. Change as transfer, carry, turning, pattern, network, field, sharing, evidence and fluid. Parts VI–VIII are the bias vector matrix. |
| `twoways/` | one finite quantum walk, exact in V, read in Schrödinger's order and in the path integral's order, then put on the PL engine. Equal outputs; the primitives coincide only while no two paths share a boundary slot; both continuum completions breach θ. |
| `bias-matrix/` | the bias matrix rebuilt on the PL kernel (`pl/PROCESS.py` copied unchanged): classical vs relational, six domains including the Daodejing in classical Chinese, and the self-loop priced on the kernel's ledger. |

## Checking

Run `sh check.sh` (Python 3; about 12 minutes). CI runs it on every push. Each part's own check is compared with its
recorded verdict; a planted wrong expectation must fail the harness.

| Check | Recorded verdict |
|---|---|
| `relational-mechanics/tools/check.py` | 14 of 14 hold |
| `relational-mechanics/tools/build_book.py --check` | 33 units, 134 claims, 0 failed |
| `twoways/tools/check.py` | PASS |
| `bias-matrix/tools/check.py` | PASS |

Related repositories:
- **framework:** the kernel and the carrier library;
- **PL-LEAN:** the calculus and backpropagation proved in Lean with no axioms;
- **chip:** the method on microcontrollers;
- **rigor:** the instruments for testing claims.

MIT (see LICENSE). Each folder keeps the licence it came with.
