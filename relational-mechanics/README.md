# Relational Mechanics

A physics workbook in rate calculus, for bare-metal C and robotics. It uses no independent variable: no `t`, and no
`x` as a container. Places hold quantities. Every change is a trade or a counted door. Every noun is a reading at a cut.

The same seven lines build a spring, a collision, a slime mold's network, a message finding its way across a swarm of
boards, shared work, and a stirred cup of coffee. That is the point. One pattern, easy to code, and it evolves under
constraint: change a share or a threshold and the pattern reconfigures, with its books still closed.

## The pattern

1. Places hold quantities.
2. Every change is a transfer (one take, one give) or a counted door.
3. So the books close: start + entered = held + left, every latch.
4. A latch is a round, and the count of latches is a place.
5. Theta is a named refusal and a wall.
6. Loaded history, drag, reconfiguring, venting: James Pugmire's useful pattern.
7. Every noun is a reading at a cut.

## Reading it

Start at [`book/00_how_to_read.md`](book/00_how_to_read.md). Each unit has:
- a big question;
- demonstrations, whose every number is printed by running them;
- a "why does this work";
- Try It Yourself, with its answer;
- practice;
- its checks, folded at the end.

| Part | Units |
|---|---|
| I. The bookkeeping | 01 places · 02 transfer · 03 books · 04 latches · 05 carry · 06 theta · 07 the pattern |
| II. Bodies | 08 motion · 09 a spring · 10 meeting · 11 turning |
| III. Networks | 12 the slime mold (LACE) · 13 one field · 14 sharing work · 15 evidence |
| IV. Fluids | 16 a tube · 17 a box · 18 a spoon, and the whirlpool |
| V. Method | 19 one pattern everywhere (the coding recipe) · 20 checking · 21 answers |
| VI. Models as biases | 22 the bias vector matrix · 23 closure, and the snap · 24 two models of reality in one matrix · 25 snaps, history, and head starts |
| VII. The matrix, widened and turned on itself | 26 five more domains · 27 the Daodejing, in its own syntax · 28 the matrix fed into itself · 29 what cannot be undone |
| VIII. The matrix de-reified | 30 drag, and the matrix's own reification · 31 the alphabet emerges, and the map at its door · 32 my readings, fed into the matrix |

## Running it

Python 3.10+, with nothing to install.

```
python3 tools/build_book.py           # runs every unit in src/, writes book/
python3 tools/build_book.py --check   # runs every claim, writes nothing; exit 1 on any failure
python3 tools/check.py                # all checks, each with a planted fault it must catch
python3 tools/wordlint.py             # refused words
python3 tools/ledger.py verify        # the ledger's hash chain
```

`src/` is what is edited. `book/` is built from it. `relmech/` is the library the units run:

| Module | What it holds |
|---|---|
| `core` | places, moves, doors, books, named refusals |
| `carry` | rates in whole numbers |
| `mech` | bodies, springs, meetings |
| `turn` | headings without angles |
| `pattern` | the useful pattern's flux |
| `network` | LACE |
| `field` | flood and descent |
| `share` | shared work |
| `evidence` | reach |
| `fluid` | air and water as places |
| `bvm` | the bias vector matrix: commitments, nouns, contexts enumerated, clash cores, snaps, the order census |
| `domains` | biology, electronics, psychology, the Daodejing, computing, economics: commitments and contexts |
| `selfmatrix` | the matrix's rules as commitments, its own runs as contexts, and the loop to a fixed point |
| `evolve` | emergent alphabets, the map at its door with its start in its rule, and the author's readings at two cuts |

The library is Python so the book can run its own claims. Every rule is whole numbers and fractions, and moves to C on
a chip line for line. The ESP32 versions live in the rate-calculus repo (YADO, REN, MOLD, LACE).

## Status

134 claims in 33 units, all holding. Ten planted faults are each caught, and so are a planted false claim and a
planted refused word. `python3 tools/bvm_web.py` and `python3 tools/self_web.py` redraw the figures. See [FALSIFIERS.md](FALSIFIERS.md) for what
would break the book's claims, and the ledger for what was claimed and what failed on the way.

## Credits

Relational mechanics, the useful pattern and the slime-mold lineage are James Pugmire's. The bookkeeping follows his
*Every Number Is a Rule* (rate calculus). See [CREDITS.md](CREDITS.md). MIT licence.
