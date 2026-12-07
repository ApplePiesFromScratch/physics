# Relational Mechanics

*A physics workbook in rate calculus. Companion to* Every Number Is a Rule.

## How to read this book

*Every Number Is a Rule* built every number this physics needs from fractions and four moves on Readings, with no
number assumed to exist ahead of its rule. This book does the same for physics. It never uses an independent variable:
there is no `t` that things happen "in". There are places, what they hold, and the trades between them. Time is a count
of rounds, read like any other count.

One pattern runs through every unit. It is James Pugmire's *useful pattern*, put to work as rules:

1. **Places hold quantities.** A place is wherever something is held: a cell of air, a body on a line, a link in a
   network, a worker's readiness.
2. **Every change is a transfer.** One take, one give. Or an entry from outside through a named door, counted.
3. **So the books close.** For every quantity: start + entered = held + left. It is forced by the construction, not hoped for.
4. **A round is a latch.** The count of latches is a place too. "When" is read off gaps between counts.
5. **Theta is a named refusal.** Below it, a reading becomes a wall. A wall is a relation, not a thing.
6. **Patterns carry a loaded history.** It sets what they demand of the gradients around them. The simplest go fastest.
   They meet drag where they share places. Past their stability boundary they reconfigure, and they vent simplicity
   back.
7. **Every noun is a reading at a cut.** A "swirl", a "particle", a "network" is never stored. It is read, at a
   stated cut, from what the places hold.

The same seven lines build a spring, a slime mold's network, a message finding its way home and a stirred cup of
coffee. That is the claim of this book, and every unit is a piece of evidence for it, or against it.

### What each unit has

- **Big Question.** What the unit is for.
- **Demonstrations.** Code from the `relmech` library, and its output. Every number shown was printed by running it.
  Nothing is typed in by hand.
- **Why Does This Work?** The mechanism, in the book's own terms.
- **Try It Yourself.** A question with its answer straight after.
- **Practice.** Questions whose answers are in Unit 21.
- **Checks.** Claims that `tools/build_book.py` tests every time the book is built, including planted faults that must
  make a check fail. If one stops holding, the book does not build.

### Words used carefully

- A **reading** is a rule applied at a **cut** (a grain, a loop size, a window of latches). It is not the thing measured.
- **Exact** means the two sides are equal as whole numbers or fractions, not close.
- **Tiers**, from *Every Number Is a Rule*:
  - FORCED: follows from the construction;
  - EMPIRICAL: seen in a run;
  - STIPULATED: a choice.

  Each claim says which it is.

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
Places(["a"]).books()
```
</details>
