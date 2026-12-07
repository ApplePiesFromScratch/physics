# Unit 14: Work shared by thresholds

> **BIG QUESTION.** In an ant colony nobody hands out jobs, yet the work gets done and workers specialise. What
> relations does that take?

Thresholds. Each kind of job has a **call** that grows while its jobs wait. Each worker has a **threshold** for each
kind. A free worker takes a job when that kind's call is at or over its own threshold. Doing a kind lowers that
threshold, and not doing it raises it slowly. That is all. REN's boards share work by the same relations.

### Demonstration 1: with learning, and without (the null)

```python
from relmech.share import Work
runs = {}
for learn in (True, False):
    w = Work(learn=learn)
    books = all(w.latch() is None and w.books() for _ in range(3000))
    runs[learn] = w
    print("learning" if learn else "fixed   ", "| offered", w.offered, "done", w.done, "waiting", sum(w.wait),
          "| specialists", w.specialists(), "of 10 | books every latch:", books)
```

```text
learning | offered 2000 done 1953 waiting 41 | specialists 6 of 10 | books every latch: True
fixed    | offered 2000 done 1781 waiting 213 | specialists 4 of 10 | books every latch: True
```

Jobs arrive 2 every 3 latches (a carry). With thresholds that learn, fewer jobs wait and most workers end up doing one
kind. With fixed thresholds (the null), the same workers spread their effort and more jobs wait.

### Demonstration 2: the same rule at a second cut (more work than workers)

```python
for learn in (True, False):
    w = Work(learn=learn, arrive=(3, 4))
    for _ in range(3000): w.latch()
    print("learning" if learn else "fixed   ", "| arrive 3 every 4 latches: waiting", sum(w.wait), "| specialists", w.specialists())
```

```text
learning | arrive 3 every 4 latches: waiting 547 | specialists 6
fixed    | arrive 3 every 4 latches: waiting 463 | specialists 1
```

Overloaded, learning leaves **more** jobs waiting than the null. Specialists stop answering other kinds' calls, and a
queue builds where nobody is ready. "Learning helps" held at one cut and failed at the other, so it is a reading of the
cut as much as of the rule.

> **WHY DOES THIS WORK?** The call is a loaded history of waiting, and the threshold is a loaded history of doing. A
> worker takes a job where its history matches the work's history: "fitness" in James's words, does your loaded history
> match the local coherence space? Nobody assigns roles. Roles are readings of thresholds at a cut.

### Try It Yourself

What would happen if thresholds learned but never rose back when idle?

*Answer:* a worker's first kind would keep the lowest threshold for ever. Specialisation would freeze on first
contact, even after that work stopped coming.

### Practice

1. Write the books for jobs: what is offered, and where does each job end up?
2. Where are calls and thresholds in REN?
3. Why is "specialist" a reading and not a role?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
runs[True].specialists() > runs[False].specialists()
sum(runs[True].wait) < sum(runs[False].wait)
runs[True].books() and runs[False].books()
```
</details>
