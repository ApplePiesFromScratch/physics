# Unit 21: Answers, and what this book never needed

Answers with a number were run. Their checks are at the end. Answers that are a suggestion say so.

### Unit 1: Places
1. Centre of mass, temperature, pressure, density: each compares quantities held across places.
2. It is a reading. Stored apart, it can drift from the places it reads, and nothing in the books would notice.
3. The thermometer's own place, at the latch it settled, against the scale it was marked with.

### Unit 2: Transfer
1. `move("stuff", a, b, held(a) // 2)`. With an odd amount, the extra one stays in a. Nothing is rounded away.
2. 0 is a quantity, and it would enter the books as one. A named refusal is not a quantity, so the caller must decide
   what to do with it.
3. Momentum and position along the swing. Stuff and mass are not signed.

### Unit 3: Books
1. start + heater = held + window, for warmth, every latch.
2. A wrong rule made only of transfers (Unit 17). Or the right rule with the wrong order of trades (Unit 9's swapped
   order). Books guard conservation, not working.
3. A fault and its opposite can cancel by the end. Checking every latch puts the fault at its latch.

### Unit 4: Latches
1. The rule says latch 21, at place 14. The average says 4 / (2/3 − 1/2) = 24. The carries' phases decide, as in
   Demonstration 2 (checked below).
2. A rate compares two counts. "The rate of x" names only one of them.
3. Not of the time it slept. It counts cycles, so it reads the gap between two wakings as zero (guide 23, #21).

### Unit 5: Carry
1. With num ≤ den, the carry can pass den at most once per latch, so `if` and `while` agree.
2. Split it: 355 = 3 × 113 + 16. Give 3 pulses every latch, and run Carry(16, 113) for the rest. The carry stays
   below 113, so carry + 16 is at most 128, inside 8 bits. The total is the same rule (checked below).
3. Carry(7, 5). Books: count × 5 + carry == latches × 7, and 0 ≤ carry < 5.

### Unit 6: Theta
1. A take of 0 looks like a take that worked. A named refusal cannot be mistaken for a quantity.
2. A shoreline: the place where water's depth reads below what a boat needs. Nothing is there but a reading.
3. Laid memory then only grows, so in time every place reads above theta. The walls vanish, and so do the paths.

### Unit 7: Pattern
1. Its loaded history is small, so its next turn comes soonest. It is served most often, so it spreads first.
2. Give them separate fields. Drag is read from a shared one.
3. `if p.L > self.THETA:` (UP5), with the reconfiguring line under it.

### Unit 8: Motion
1. The mass-1 cart moves 3 places and the mass-3 cart moves 1. The difference is 2 (checked below).
2. Position is not traded. It changes by reading momentum. No take or give is involved, so there is nothing to book.
3. `move("mom", rocket, exhaust, n)` with n negative, so the rocket gains forward momentum and the exhaust gains the
   same amount backwards. The exhaust's stuff leaves the rocket through a door.

### Unit 9: Spring
1. Each spring trades with its own wall: `enter("mom", bob, −k₁·x₁, "wall1")`, then the same for wall 2, then the
   bob moves.
2. The cross term carries k/m as a factor. Small k/m means a small correction per latch.
3. Booked: momentum, exactly, between the two bobs. Readings: the stretch, the kept quantity, and the energy.

### Unit 10: Meeting
1. Hand over 5. The light body holds 1 and the heavy one 5. The total is still 6. Twice the kinetic reading falls from
   36 to 6 (checked below).
2. Into a warmth quantity, held in both bodies and given by the same move that hands the momentum.
3. A move takes and gives the same amount, whatever the amount is.

### Unit 11: Turning
1. (−7/25, 24/25), which is heading(4, 3) (checked below).
2. Positions are read against the grid's places. A heading only multiplies, and stays on the ring exactly.
3. heading(15, 56) = (2911/3361, 1680/3361): 0.86611 against 0.86603, and sine 1680/3361 against 1/2 (checked
   below).

### Unit 12: The slime mold
1. Laying memory is a counted door in ("laid"), and forgetting is a counted door out ("forgotten"). Walking straight
   moves a walker, which is not booked. The wall is a reading. Theta and the share forgotten are choices.
2. Every place is above theta, so no place is a wall. The walkers have nothing to turn from, and memory spreads evenly.
3. start + laid = held + forgotten + cut.

### Unit 13: Field
1. Flood from both. Each place reads its nearest goal. A walker reaches the goal its start is nearest.
2. Routes go stale when a board goes quiet. A field rebuilt from beacons re-runs the moment a beacon stops.
3. Not run. The flood stops being one ring per latch: a costly place holds its ring for 3 latches before passing it on.
   Walks bend around costly ground when going round costs less.

### Unit 14: Sharing work
1. offered = done + waiting + in hand. Each job ends in exactly one of the three.
2. A board's call is its queue of messages for a role. Its threshold is how much it takes to take up the role.
3. It is read off who took which jobs, over a span of latches. Nothing in the rule holds it.

### Unit 15: Evidence
1. The slime mold. Reach is a reading of answers laid against silences.
2. Silence where no answer was due tells nothing. Counting it would lower good ways for no reason.
3. A suggestion, not a measurement: from the middle, most routes pass through the liar. So boards whose every short
   way crosses it have no clean way to compare against.

### Unit 16: Tube
1. Even crowding would then push. A place would gain momentum with nothing pushing on it, and the books would open.
2. Not run. Upwind carrying spreads it a little anyway, but waves the steps leave behind would no longer be smoothed.
3. The two end walls. Each takes momentum through its door.

### Unit 17: Box
1. "Stuff stays within 10 % of 1000". The together-run fails it at latch 78.
2. A book counts what moved. A growing wave moves stuff and momentum in pairs, so the books close every latch.
3. Unit 9 (the kept quantity) and Unit 17 (stable waves).

### Unit 18: Spoon
1. Yes. At half the drag (DSH = 5), loop 7 reads 4,856 after 400 latches, against 3,477 (checked below).
2. A suggestion, not a measurement: its loop encloses all of the flow the spoon set turning, and drag passes turning
   outward from the inner rings. So the outer loop still reads the turning after the inner ones have handed theirs on.
3. A loop of walkers held by memory walls: a configuration kept by its constraints, gone once the walking stops.

### Unit 19: One pattern
1. Run below: two tanks, one pipe, one book.
2. The readings at a cut.
3. Dye's own books, start + entered = held + left, and a rule that moves dye only with the warmth it rides.

```python
tanks = Places(["salt"])
tanks.put("salt", "A", 900); tanks.put("salt", "B", 100)
for n in range(200):
    flow = (tanks.held("salt", "A") - tanks.held("salt", "B")) // 8          # the pipe passes a share of the difference
    tanks.move("salt", "A", "B", flow)
print("A:", tanks.held("salt", "A"), "B:", tanks.held("salt", "B"), "| books:", tanks.books())
```

```text
A: 503 B: 497 | books: True
```

The tanks settle to within a few grains of each other. They stop where a share of 1/8 of the difference rounds to
zero: a difference under 8, which is a reading of the rule's share.

### Unit 20: Checking
1. Flood with no walls, as though the flood ignored them. Unit 13's check needs 27 steps through the gap. The faulty
   flood gives 19 (checked below).
2. 1/(1 + 2 + 1) = 1/4. L ≥ C, so stop patching and reconfigure.
3. A kill line written after the read is fitted to it, and could not have failed.

## What this book never needed

- An independent variable. No `t` and no `x` as a container. Latches are counts, and places are where quantities are.
- Equations of motion. Every change was a trade, and every law was a book.
- Infinitesimals or limits. Rates were carries, and whole numbers carried everything.
- Angles. Headings are pairs from whole numbers.
- Properties stored on things. Every noun was a reading at a cut.
- A boolean promise. Every check was planted with a fault it had to catch.

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
do from relmech.carry import Carry
do a4, b4 = Carry(2, 3), Carry(1, 2); pa4, pb4, n4 = 0, 4, 0
do while pa4 < pb4: n4 += 1; pa4 += a4.tick(); pb4 += b4.tick()
(n4, pa4) == (21, 14)
do c5 = Carry(16, 113); cnt5 = 0; top5 = 0
do for _ in range(10000): cnt5 += 3 + c5.tick(); top5 = max(top5, c5.carry + 16)
cnt5 * 113 + c5.carry == 10000 * 355 and top5 <= 255
do from relmech.mech import Line
do L8 = Line(); L8.body("one", 0, 1, p=3); L8.body("three", 0, 3, p=3); L8.latch()
L8.x["one"] - L8.x["three"] == 2
do M10 = Line(); M10.body("light", 0, 1, p=6); M10.body("heavy", 1, 5, p=0); M10.P.move("mom", "light", "heavy", 5)
(M10.p("light"), M10.p("heavy"), M10.kinetic2()) == (1, 5, 6) and M10.P.books()
do from relmech.turn import heading, compose
compose(heading(1, 2), heading(1, 2)) == heading(4, 3) == (Fraction(-7, 25), Fraction(24, 25))
abs(float(heading(15, 56)[0]) - 0.8660254) < 0.0001
do from relmech.fluid import Fluid
do f18 = Fluid(16, 16, DSH=5)
do for _ in range(400): f18.spoon(4, 4, 7, 6); f18.latch()
f18.turning(4, 4, 7) == 4856 and all(f18.books())
tanks.books() and abs(tanks.held("salt", "A") - tanks.held("salt", "B")) < 16
do from relmech.field import flood, descend
do wall = {(10, y) for y in range(0, 9)}
(len(descend(20, 10, flood(20, 10, wall, (19, 5)), (0, 5))) - 1, len(descend(20, 10, flood(20, 10, set(), (19, 5)), (0, 5))) - 1) == (27, 19)
```
</details>

## Answers to Part VI (Units 22–25)

### Unit 22: The bias vector matrix
1. Every anchor carries the same flow both ways only when each node's coherence matches its number of anchors. A level
   start would push flow from lightly anchored nodes toward heavily anchored ones until it settled there.
2. Your own. For most people "reification" is one.
3. `snapped`.

### Unit 23: Closure
1. Yes. 1 − k/(n − 1) = (n − 1 − k)/(n − 1), which is always a letter (checked in Unit 23).
2. Min: the smaller of two letters is always a letter, on any alphabet. Product leaks from V3 on.
3. A form that offers only "yes" or "no" to a half-true statement. The answer that has no box is snapped to one.

### Unit 24: Two models
1. One elapsed time clashes with the clocks on its own, so adding "latches per path" makes no smaller clash. A core
   must be minimal.
2. Momentum conservation. The collision fits it, and no context contradicts it.
3. Not run. The kinds would be "true", "false" and a named "undefined". A structure fits when its value matches what
   the sentence says of itself. Neither "true" nor "false" fits, so the core is the commitment that every sentence is
   true or false. "Undefined" fits as a named refusal.

### Unit 25: Snaps
1. A one-member core has a single hitting set, the member itself, so there are never two cheapest sets to tie.
2. From a level start: bell, pm, simultaneity, twins, theseus, billiards, expansion (checked below). From the
   anchoring start it is dropped in every order.
3. "Values are readings" is in a clash only against realism. It goes only where realism holds more coherence, which
   takes a classical head start: at threefold, in 720 orders.

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
do from relmech.bvm import Matrix, MODELS, contexts
do _c = {c.key: c for c in contexts()}
"P" in Matrix(MODELS["classical"], start="uniform").run([_c[k] for k in ("bell", "pm", "simultaneity", "twins", "theseus", "billiards", "expansion")]).alive
```
</details>

## Answers to Part VII (Units 26–29)

### Unit 26: Five domains
1. One where two fixed readings fail only together: for instance, additive genes and fitness as a fixed ranking, met
   in a population whose trait sets its fitness.
2. Another reading: the voltage over current at 100 mA, about 720 mV over 100 mA, 7.2 ohms by the same 60 mV per
   tenfold. Not run.
3. A stored copy holds only what was stored. The glass was never in the film, so reading out a copy cannot add it.

### Unit 27: The Daodejing
1. Unit 9's spring: its stretch reverses at every swing, read latch by latch.
2. Because it fixes a name to a reality, which is the commitment the matrix tests. The tag names the commitment, not
   the philosopher.
3. That the matrix's surest knowledge is the part it cannot state as a verdict: its own start, which stays theta.

### Unit 28: The matrix fed into itself
1. Because no run separates the two starts. A head start changes strength, and strength only decides between
   commitments that some context sets against each other.
2. A run in which every order of contexts ends the same way, from either start.
3. A property of any judge that judges itself: the halting program and the liar have the same shape.

### Unit 29: What cannot be undone
1. The encoder reading ("fixed" on top). Have someone else write the glosses, without seeing these, and take the nouns
   mechanically again.
2. A context whose structures differ only in how strength starts, such as one where a clash's two sides anchor
   different numbers of nouns, judged against a measured outcome.
3. A counted door, "re-entry": a snapped commitment comes back with the coherence a later context feeds it, and the
   books carry it.

## Answers to Part VIII (Units 30–32)

### Unit 30: Drag
1. Drag only takes, and nothing enters, so every place runs down. A pattern no context feeds pays its load until
   nothing is held.
2. Free choice or the relativity principle: each anchors three nouns, so it pays least.
3. start + held (fed by contexts) = held now + left through strained, snapped, mu and drag.

### Unit 31: Emergence and the door
1. One whose averages are already in it, such as {0} or {1}, a single letter.
2. A refusal makes no claim, so nothing can contradict it. A clash needs two writes that cannot both hold.
3. V: the path memory above theta, the rooms. G: lay, forget, walk. Theta: memory below the threshold, where walkers
   turn.

### Unit 32: My readings
1. "Order changes the classical model's end state from a level start, with no drag or drag up to 2": it names its cut.
2. A core needs a set no structure satisfies. Two readings true of every same run are satisfied together wherever
   either is.
3. Yours to name.
