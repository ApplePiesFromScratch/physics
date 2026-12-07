# Unit 3: The books, and why they close

> **BIG QUESTION.** Conservation laws are usually discovered and then trusted. Can a model's conservation be checked,
> every round, instead?

Yes. Because every change is a transfer or a counted door, for every quantity:

**start + entered = held + left**

This is the **books**. It holds after every move, by construction. Checking it each latch costs one sum. A model
that writes a value directly, the way most code does, breaks it at once, and the books say so at that latch.

### Demonstration 1: a thousand random transfers, and one set

```python
import random
rng = random.Random(5)
P = Places(["stuff"])
for k in range(5):
    P.put("stuff", k, 200)
held_every_time = True
for step in range(1000):
    a, b = rng.randrange(5), rng.randrange(5)
    P.move("stuff", a, b, rng.randrange(60))
    held_every_time = held_every_time and P.books()
print("books held after every one of 1000 transfers:", held_every_time)
print("refused as short:", P.refused)
P.assign("stuff", 2, P.held("stuff", 2) + 1)      # the usual line: set a value
print("after one set:", P.books())
```

```text
books held after every one of 1000 transfers: True
refused as short: 120
after one set: False
```

The planted line `assign` adds one unit from nowhere. The books open on that latch, not "eventually".

> **WHY DOES THIS WORK?** Each transfer adds n to one place and takes n from another: the total cannot move. Each
> door changes the total by exactly what its count records. So the identity is not an approximation that drifts. It is
> FORCED, and a failure can only mean a line that is not a transfer.

### What the books do not prove

The books guard conservation. They do not guard whether a model **works**. A frozen model, where nothing moves at
all, balances perfectly. So does a model whose waves grow until the picture is nonsense (Unit 17 shows one). The books
are the first check, never the last. Beside them, a model needs:

- **a range check:** no place goes empty or negative where it cannot;
- **readings with kill lines written first:** for example, "the pulse's front passes place 80 by latch 60".

### Try It Yourself

A box starts with 1000 stuff. A feed puts in 50, a drain takes 20, and the places now hold 1031. Do the books close?

*Answer:* no. 1000 + 50 = 1050 must equal 1031 + 20 = 1051. One unit came from nowhere: look for a line that sets.

### Practice

1. Write the books for warmth in a room with a heater (a door in) and an open window (a door out).
2. A model's books close every latch, but its answer is wrong. Name two ways that can happen.
3. Why check the books every latch, rather than once at the end?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
held_every_time
P.books() == False
```
</details>
