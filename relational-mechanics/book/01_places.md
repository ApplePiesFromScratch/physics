# Unit 1: Places hold, readings are cut

> **BIG QUESTION.** Physics talks about objects with properties: a ball has a mass, air has a pressure. What is there
> before the object?

Places, and what they hold. A place is wherever something is kept: a cell of air, a body's store of momentum, a link
between two boards. What a place holds is a whole number or a fraction of some quantity. Nothing else is stored.

### Demonstration 1: three places, one quantity

```python
P = Places(["stuff"])
P.put("stuff", "left", 600)
P.put("stuff", "middle", 300)
P.put("stuff", "right", 100)
print("held:", {k: P.held("stuff", k) for k in ("left", "middle", "right")})
print("total:", P.total("stuff"))
print("the most is at:", max(("left", "middle", "right"), key=lambda k: P.held("stuff", k)))
```

```text
held: {'left': 600, 'middle': 300, 'right': 100}
total: 1000
the most is at: left
```

The last line is a **reading**. "The most is at left" is not held anywhere. It is computed from what is held, by a
rule (`max`) over a stated set of places (the cut). Change the cut and the reading can change: over only middle and
right, the most is at middle.

> **WHY DOES THIS WORK?** A property like "the heaviest" or "the centre" is a comparison among places. It only exists
> while some rule compares them. Storing it would freeze a comparison into a fact. It would go stale the moment any
> place changed, and nothing would notice.

### Demonstration 2: a reading at two cuts

```python
cut_a = ("left", "middle", "right")
cut_b = ("middle", "right")
for cut in (cut_a, cut_b):
    print(cut, "-> most at", max(cut, key=lambda k: P.held("stuff", k)))
```

```text
('left', 'middle', 'right') -> most at left
('middle', 'right') -> most at middle
```

### Try It Yourself

Put 700 in "right" instead of 100. Where is the most now, over all three places? Over left and middle?

*Answer:* right (700 > 600 > 300); over left and middle, left. The reading belongs to the cut as much as to the places.

### Practice

1. Name three things physics calls properties that are really readings: comparisons among places.
2. Why is it a mistake to store "the centre of mass" in a model and update it separately?
3. A thermometer reads 20. What is the cut?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
P.total("stuff") == 1000
max(cut_a, key=lambda k: P.held("stuff", k)) == "left"
max(cut_b, key=lambda k: P.held("stuff", k)) == "middle"
```
</details>
