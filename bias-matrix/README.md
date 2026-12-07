# bias-matrix: the bias matrix on Propagation Logic

The bias matrix: commitments (classical and relational readings of physics and six other domains) carried through
contexts that test them, on James Pugmire's Propagation Logic kernel, `pl/PROCESS.py`. The kernel is the framework
repository's `kernel/pl/PROCESS.py`, copied unchanged (sha256 `0554ef0d…`, checked by P1), and its self-check passes. The mechanism follows
`mechanism/useful_pattern.py`, in exact fractions.

## Knobs (guardrail 1)

- **V**: Q for every load, speed and price, plus the truth letters of each enumerated structure.
- **G**:
  - STEP: carry a pattern through a context.
  - GUARD: guard it.
  - RECONFIG and MIGRATE: reconfigure it with a registered migration that names its cut.
  - Route choice follows the load rules: AND = + along a route, OR = min across routes.
- **θ**: a tie in a clash. Nothing reconfigures and the tie is named. On the meta ledger (budget 32), past θ the run is
  `Decohered`.
- **Mechanism**:
  - speed v = C/(C+L+drag), where drag is the other carried loads.
  - L grows by η·v.
  - In a clash, the heaviest member reconfigures. It keeps κL = 2/5·L as a narrower core (its cut named) and vents the
    rest as 3 children.
  - Load is conserved, and nothing is erased.

Stipulated, as PROCESS.py says of its own prices: κ, n, η, θ_local, each context's support C, and each commitment's
starting load. Two starting-load cuts are run: the number of nouns, and uniform 4.

## Results

All results are FORCED on the cut (the stipulations above) unless marked otherwise.

| Run | Meta bill | Cuts named | θ ties |
|---|---|---|---|
| classical, nouns | 31/2 | R@pm, G@simultaneity, T@twins, E@expansion | bell {F,L,R}, theseus {FM,I,M} |
| classical, uniform | 19/2 | T@twins, E@expansion | bell, pm, simultaneity, theseus |
| relational, both cuts | 7/2 | none | none |
| joint, nouns | 109/4 | the four classical cuts, plus RV@bell, RO@simultaneity, RI@theseus | bell, theseus |
| joint, uniform | 49/4 | T, E | 8 ties, each relational member tied with a classical one |

**Order census (all 5040 orders).** The classical model ends in 2 distinct states at the nouns cut and 1 at uniform.
At the nouns cut, the bell tie resolves to cutting L in half the orders.

**The joint model is decided by the starting load, not the model tag.** At the nouns cut, relational commitments with
more nouns outweigh their classical rivals and are the ones cut. At uniform load, every mixed clash is θ.
"Relational wins" is therefore not FORCED here: it is STIPULATED by the cut.

**Domains, each on its own contexts.** Results are identical at both cuts, because every domain clash has a single
member: the measured structure alone refutes it, and load plays no part.

- Biology: B_GENE@coat, B_FIT@hawkdove, B_KIND@ring.
- Electronics: E_R@diode, E_BIT@logic.
- Psychology: P_RANK@decoy, P_STORE@recall, P_INV@framing.
- Daodejing: 正名 (Z_ZHENGMING) @longshort and @andname; the 77 half-lines read alone are cut (HEAVEN@incomes,
  HUMAN@tanks); D77 as written is kept.
- Computing: C_VAL@overflow, C_ASSOC@floats, C_DEC@halting.
- Economics: X_VAL@diamond, X_GROW@growth.
- No relational reading is cut in any domain.

**Everything at once** (physics plus six domains, every block order): all 5040 orders decohere at θ 32. The fixed-order
bill is GUARD 59/4 + RECONFIG 38 + MIGRATE 20 = 291/4. Reconfiguration alone passes θ: one budget cannot carry every
domain's fixed readings at once.

**Self-loop (`selfprice.py`).** A process's own ledger, priced on the kernel: a claim or result costs one STEP; a
fail or amendment costs RECONFIG + MIGRATE (stipulated). Past the meta budget (θ 32) the process is `Decohered`: work
may exist, but no further run is legal. Point it at any ledger written by `tools/ledger.py`.

## Run

```
python3 pl/PROCESS.py          # kernel self-check: verdict PASS
python3 tools/check.py         # claims with planted faults
python3 selfprice.py ledger/ledger.jsonl
```

`tools/check.py` prints **verdict PASS**: seven claims, five with a planted fault that must fail. P3 and P7 have no
planted fault yet.

`record/` holds the earlier bias-matrix engine (relational-mechanics Parts VI–VIII), unchanged. Only its contexts (the
enumerated structures and measurements) are reused here.

MIT, Copyright 2026 James Pugmire.
