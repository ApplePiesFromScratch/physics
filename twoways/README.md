# twoways: Schrödinger's order and the path integral's order, on one exact walk

This repo reads one finite quantum walk two ways, exactly in V. Amplitudes are Gaussian integers scaled by 5ⁿ; the
coins are (3,4;4,−3)/5 and (3,4i;4i,3)/5.

- **The state reading** (Schrödinger's order): the state is primary, and one step U acts on it n times.
- **The path reading** (the path integral's order): a path is the coin sequence between the boundary readings, its
  weight is the product of its step ratios, and the state is a summary of the paths.

Both readings then go onto the PL engine as commitments (kernel `pl/PROCESS.py` unchanged).

```
python3 walk.py; python3 clash.py; python3 tools/check.py     # verdict PASS, 4 checks, 4 planted faults caught
```

## What the libraries do (read, not run)

- **Mathlib** (31f0af0):
  - `integral_undef`: the integral of a non-integrable function is 0.
  - `NormedSpace.exp` falls back to the value 1 where it cannot be built, and is a series `.sum` otherwise.
  - Two undefined integrals are therefore provably equal: both are 0.
- **PhysLean** (22985cd) has only Schrödinger's order.
  - In `FiniteTarget`, the Hamiltonian is the primary structure field.
  - Time evolution is `NormedSpace.exp(−itH/ħ)`, with t ∈ ℝ as an independent variable.
  - It has no path integral: Feynman diagrams appear only in perturbation theory, and its lattice QFT file is a stub.
- **Lean core** (`PL.Junk` in the framework repository's `carriers/lean/PropagationLogic.lean`, no axioms):
  - `(1:Nat)/0 = (2:Nat)/0` and `(1:Nat)/0 * 0 ≠ 1`.
  - A ratio slot is answered with a value, so two ratios with no anchor are asserted equal.
  - The PL reading answers the same slot with θ.

## Results

| Claim | Tier | Result |
|---|---|---|
| Summing all 2ⁿ paths' step-ratio products gives the evolved state, at every slot, n ≤ 12 | FORCED (exact run) | holds |
| Books: the slot totals are 25ⁿ in the state reading and also in the paths-read-alone reading (Σ\|a\|²) | FORCED | both hold |
| Per slot, the two readings differ: Σ\|a\|² / \|Σa\|² runs from 137/4410 to about 616×, at 20 of 24 slots (n = 12) | FORCED | holds |
| Some slot that paths reach has amplitude exactly 0 | sealed, then **failed** | not for any non-degenerate rational coin with c ≤ 25 and n ≤ 12 |
| Paths' own shares equal the state reading (each path ends in its own slot); the primitives stay two types, a state and a configuration between boundaries | FORCED | exactly for n ≤ 2; fails from n = 3, the first step where two paths share a boundary slot |

**On the engine, at both starting-load cuts.** Meta bill 75/4; nothing decoheres.

| Commitment | Outcome |
|---|---|
| EQ (equal outputs make one primitive) | cut at the exact walk |
| PROB (each path carries its own share) | cut at the slot readings (which reading an apparatus reports is cited: the Born rule) |
| SCH (the Hamiltonian as the value of a rate at a vanishing interval) | cut where the ratio's anchor is zero |
| PATHC (continuum normalisation per vanishing slice; cited) | cut at the same place |
| ZERO (a ratio to zero is a value) | cut at the same place |
| SCHR (state primary, finite-step rule) | carried |
| PATH and PATHR (configurations primary, finite slicing) | carried |
| STEP and THETA | carried |

Every core has a single member.

## What it shows

1. **Opposite orders of primacy do not contradict each other.** State-primary-with-a-rule and configuration-primary
   both carry everywhere. No core holds both.
2. **The contradiction is the asserted equivalence.** EQ and PROB are each refuted by the structure alone.
   - Their outputs agree exactly while no two paths share a boundary. The agreement never made the primitives one.
   - The outputs part at the first shared boundary, the same step where interference begins.
   - The similar outputs (identical totals) are what make the identification look safe.
3. **The multiplication is in a different place.**
   - The path reading squares after summing; PROB squares before summing.
   - In the binary alphabet x² = x, so the order is invisible.
   - With amplitudes it is the whole difference, as with AND read as a product: 0.5 × 0.5 is not 0.5.
4. **Both continuum forms breach θ in the same way, in opposite slots.**
   - Schrödinger's generator is a rate whose interval is driven to zero.
   - The path integral's normalisation is per slice as the slice width is driven to zero.
   - Each finite form (SCHR, PATHR) stays in V; the completion is the breach.
   - Mathlib's convention (ZERO) is what lets both completions type-check: an undefined integral reads 0.
5. **A zero step ratio is not a path.** Counting coin sequences through a 0 entry as reachable counts a dead isolator
   as a relation; `walk.paths` drops them.

Cited, not run: the Born rule (which slot reading an apparatus reports); the continuum path-integral normalisation
∝ ε^(−1/2) (Feynman–Hibbs); that no countably additive measure realises Feynman's integral (Cameron, 1960).

MIT, Copyright 2026 James Pugmire.
