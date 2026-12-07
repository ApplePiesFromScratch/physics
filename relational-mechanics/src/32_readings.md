# Unit 32: My readings, fed into the matrix

> **BIG QUESTION.** Units 22–31 drew readings from the matrix. Those readings are biased vectors too: the book's own. Put them
> in as commitments. Which survive a second cut?

Sixteen readings go in: eleven as written in these units, and five qualified twins that name the cut they hold
at. Each is read at the cut it was made at (A) and at one second cut fixed before the run (B):
- stamped doors counted as failures;
- drag 2 per anchor;
- nouns taken mechanically from the glosses;
- a different commitment dropped;
- the joint model instead of the classical one.

A reading survives only if it holds at both.

### Demonstration 1: the two cuts

```run
from fractions import Fraction
from relmech.selfmatrix import observations
from relmech.evolve import READINGS, cut_contexts, read_at, quantifiers
obs = observations()
cuts, TA, TB = cut_contexts(obs)
keys = [k.key for k in READINGS]
for k in READINGS:
    print("%-5s A %-5s B %-5s  %s" % (k.key, TA[k.key], TB[k.key], k.text))
```

### Demonstration 2: what survives, and what the failures share

```run
fail = [k for k in keys if not (TA[k] and TB[k])]
surv = [k for k in keys if TA[k] and TB[k]]
print("fail:   ", fail)
print("survive:", surv)
q = quantifiers(keys)
print("universal words per reading: failing %s, surviving %s" % (Fraction(sum(q[k] for k in fail), len(fail)), Fraction(sum(q[k] for k in surv), len(surv))))
```

Five of the book's readings fail:
- "Every joint core holds a classical commitment" fails once a stamped door counts as a failure.
- "The top failing noun is property or value" fails under mechanical nouns.
- "A forced tie-break lets names decide" fails in the joint model, which has no ties.
- "The relational model never clashes" fails at the strict cut, where its stamped door becomes a clash.
- "Strength follows anchoring" fails at the cut it was made at (Unit 30).

Each failing reading's qualified twin survives, and each twin differs in one way: it names the cut at which it holds.

A guess was sealed that the failures would use more universal words ("every", "never", "only"). They use fewer: 2/5 a
reading against 6/11 for the survivors, because the twins say "every" and "only" too. What failed was not
universality. It was leaving the cut unnamed: the same excerpting Unit 27 found in the Daodejing, done by an encoder to
its own results.

"The matrix cannot choose its own start" and "each start is its own map" both hold at both cuts. They do not clash:
they predict the same runs. The matrix cannot separate them, and should not. The difference is in the gloss: one
makes a mystery of a map, the other does not. With drag, the lighter gloss, anchoring fewer nouns, would hold more.

> **WHY DOES THIS WORK?** A reading is a commitment with a cut left implicit. Read at a second cut, the implicit cut
> becomes visible, and a reading that holds only at its first cut fails there. Naming the cut costs a few words and
> removes the failure. That is the book's habit, "read every result at two cuts", now applied to the book's own
> sentences.

### Try It Yourself

Which reading would you add a third cut to first, and what would that cut be?

*Answer:* not run; any is open. My choice would be the strain-spread reading (I10). It held at both cuts (17 % against
3 % at drag 2), but both cuts share one encoding of the time nouns. A third cut would anchor identity without "time".

### Practice

1. Write a qualified twin for "Order changes the classical model's end state, from a level start" that would survive a
   cut where it fails.
2. Why can two readings that predict the same runs never form a core?
3. Name a sentence in your own work whose cut is implicit.

```check
sorted(fail) == ["I1", "I11", "I13", "I4", "I9"]
all(TA[k + "Q"] and TB[k + "Q"] for k in ("I1", "I4", "I9", "I11", "I13"))
not TA["I13"] and TB["I13"]
TA["I6"] and TB["I6"] and TA["I6Q"] and TB["I6Q"]
Fraction(sum(q[k] for k in fail), len(fail)) < Fraction(sum(q[k] for k in surv), len(surv))
read_at("B", obs)[1]["rates"] == (Fraction(143, 840), Fraction(5, 168))
```
