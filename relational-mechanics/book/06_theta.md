# Unit 6: Theta, a refusal and a wall

> **BIG QUESTION.** What does a model do where an answer does not exist, or where a reading is too faint to trust?

It refuses, by name. In *Every Number Is a Rule*, a rate against a still Reading is **theta**: not infinity, not
zero, a named refusal. Here theta does a second job. A reading below a stated threshold is read as a **wall**. A wall
is not a thing put somewhere. It is a relation: too little of something, compared with theta.

### Demonstration 1: a refusal passed along, not hidden

```python
P = Places(["stuff"])
P.put("stuff", "a", 3)
r = P.move("stuff", "a", "b", 5)
print("asked for 5 from 3:", r, "| is it a number?", isinstance(r, int))
print("a still holds", P.held("stuff", "a"), "| refusals counted:", P.refused)
```

```text
asked for 5 from 3: short | is it a number? False
a still holds 3 | refusals counted: 1
```

### Demonstration 2: memory below theta reads as a wall

```python
from relmech.network import Lace
L = Lace(W=16, H=8, walkers=0, theta=2621, R=655)
L.lay_by_hand(8, 3, 9000 - 3932)                # one place well remembered (laid by hand, counted)
for _ in range(60): L.step()                   # memory forgets: R/65536 of it each latch
print("start 3932 ->", L.at(0, 0), "after 60 latches (below theta 2621: a wall)")
print("the remembered place:", L.at(8, 3), "(still above theta: open)")
print("books:", L.books())
```

```text
start 3932 -> 2151 after 60 latches (below theta 2621: a wall)
the remembered place: 4925 (still above theta: open)
books: True
```

Nobody built the wall. The ground forgot, and below theta, "too little memory" reads as "do not go here". In Unit 12
that one relation is enough to grow a network.

> **WHY DOES THIS WORK?** A threshold turns a gradual quantity into a choice without storing the choice. The wall
> exists only while the comparison does: lay memory there again and the wall is gone. LACE's own ablation found theta
> was the one rule whose removal stopped the network forming.

### Try It Yourself

Memory 3932 forgets 655/65536 of itself each latch. Roughly how many latches until it falls below 2621?

*Answer:* each latch keeps about 99/100 of it, and 3932 × (99/100)^41 ≈ 2600. So about 41 latches. Demonstration 2's
60 latches went well past.

### Practice

1. Why is a named refusal safer than returning 0 when a take is too big?
2. Give a physical example of a wall that is a relation, not an object.
3. What happens to a theta wall if forgetting stops entirely?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
r == SHORT and P.held("stuff", "a") == 3
L.at(0, 0) < L.theta <= L.at(8, 3)
L.books()
```
</details>
