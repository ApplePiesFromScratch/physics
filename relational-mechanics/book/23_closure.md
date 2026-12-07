# Unit 23: Closure, and the snap

> **BIG QUESTION.** On true-and-false, "AND" as multiplication and "AND" as the smaller of two give the same answer
> every time. What happens when a third letter arrives?

James's own `CONTRADICTION.md` lists this as C7: the same letter, two ANDs on V3, ¼ against ½. This unit runs it at
three alphabets, and then asks what a system does with an output it has no letter for.

### Demonstration 1: the same name, two G, three alphabets

```python
from fractions import Fraction
from relmech.bvm import alphabet, leftover, closure, snap
mul = lambda a, b: a * b
mn = lambda a, b: min(a, b)
for n in (2, 3, 4):
    V = alphabet(n)
    lo = leftover(mul, mn, V)
    print("V%d %-22s disagree on %d of %d pairs; product writes outside V: %-16s min writes outside V: %s" % (
        n, [str(v) for v in V], len(lo), n * n, [str(x) for x in closure(mul, V)] or "none",
        [str(x) for x in closure(mn, V)] or "none"))
```

```text
V2 ['0', '1']             disagree on 0 of 4 pairs; product writes outside V: none             min writes outside V: none
V3 ['0', '1/2', '1']      disagree on 1 of 9 pairs; product writes outside V: ['1/4']          min writes outside V: none
V4 ['0', '1/3', '2/3', '1'] disagree on 4 of 16 pairs; product writes outside V: ['1/9', '2/9', '4/9'] min writes outside V: none
```

On V2 the two rules cannot be told apart, so any check run there would have called them one operation. That is one
context, so one witness. On V3, product writes ¼, which is not a letter. Min never leaves its alphabet: the smaller of
two letters is always a letter.

### Demonstration 2: snapping a leak back to a letter

```python
V3, V4 = alphabet(3), alphabet(4)
print("snap 1/4 on V3:", snap(Fraction(1, 4), V3))
for x in (Fraction(1, 9), Fraction(2, 9), Fraction(4, 9)):
    print("snap %s on V4: %s" % (x, snap(x, V4)))
```

```text
snap 1/4 on V3: theta
snap 1/9 on V4: 0
snap 2/9 on V4: 1/3
snap 4/9 on V4: 1/3
```

A system that must answer within its letters cannot output ¼. It has to round it to one. On V3, ¼ sits exactly
halfway between 0 and ½, so even the rounding is undefined: theta. Only a bias can pick a side. Round down and the
answer is "false"; round up and it is "half". Either answer then looks confident. On V4, every leak rounds downward
without a tie, and the leak disappears into a letter with no trace.

> **WHY DOES THIS WORK?** An operation is closed on an alphabet when everything it writes is a letter of that
> alphabet. Two operations can agree on a small alphabet and split on a larger one; the split was always in the rules,
> waiting for a context that asks. When a system has no letter for the output, it snaps to the nearest one, and the
> snapped answer looks like a valid reading. That is the hallucination: not the ¼, but the ¼ dressed as a letter. The
> remedy in this book is the same as for SHORT: give "undefined" a letter of its own, so it is named rather than
> rounded away.

### Try It Yourself

Does OR as "at least one" by the inclusion rule, a + b − ab, stay closed on V3, and does it agree with max there?

*Answer:* it writes ¾ at (½, ½), which is not a letter, and it disagrees with max only there. That is the same
shape as AND, mirrored (checked below).

### Practice

1. Is NOT as 1 − a closed on every V_n? Why?
2. Which of product and min would you trust on an alphabet you have not seen yet, and why?
3. Give an example from language of a context that forces a snap.

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
leftover(mul, mn, alphabet(2)) == [] and len(leftover(mul, mn, alphabet(3))) == 1
closure(mul, alphabet(3)) == [Fraction(1, 4)] and closure(mn, alphabet(3)) == [] and closure(mn, alphabet(4)) == []
snap(Fraction(1, 4), alphabet(3)) == "theta"
[snap(x, alphabet(4)) for x in (Fraction(1, 9), Fraction(2, 9), Fraction(4, 9))] == [0, Fraction(1, 3), Fraction(1, 3)]
do orp = lambda a, b: a + b - a * b
do mx = lambda a, b: max(a, b)
closure(orp, alphabet(3)) == [Fraction(3, 4)] and [(a, b) for a, b, _, _ in leftover(orp, mx, alphabet(3))] == [(Fraction(1, 2), Fraction(1, 2))]
do neg = lambda a, b: 1 - a
all(closure(neg, alphabet(n)) == [] for n in (2, 3, 4, 5))
```
</details>
