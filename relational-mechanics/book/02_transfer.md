# Unit 2: One take, one give

> **BIG QUESTION.** How does what a place holds change, if nothing is ever set?

By transfer. An amount leaves one place and arrives at another, in one move. Or it enters from outside, or leaves for
outside, through a named door. Those three moves are the only verbs in this physics.

### Demonstration 1: moving stuff

```python
P = Places(["stuff"])
P.put("stuff", "a", 10)
print(P.move("stuff", "a", "b", 4), "moved")
print("a holds", P.held("stuff", "a"), "and b holds", P.held("stuff", "b"))
print(P.move("stuff", "b", "a", 9), "<- a take bigger than b holds")
print("a holds", P.held("stuff", "a"), "and b holds", P.held("stuff", "b"))
```

```text
4 moved
a holds 6 and b holds 4
short <- a take bigger than b holds
a holds 6 and b holds 4
```

The second move asked for 9 from a place holding 4. It was refused **by name**: `short`. It was not allowed to go
negative, and it was not quietly trimmed to 4. A refusal is a value that says why there is no answer.

### Demonstration 2: a door

```python
P.enter("stuff", "a", 5, "feed")
P.leave("stuff", "b", 1, "drain")
print("a", P.held("stuff", "a"), "b", P.held("stuff", "b"))
print("entered:", P.entered["stuff"], "left:", P.left["stuff"])
```

```text
a 11 b 3
entered: {'feed': 5} left: {'drain': 1}
```

> **WHY DOES THIS WORK?** A transfer reads one place and writes two, and the amount it takes is exactly the amount it
> gives. So no transfer can make or lose stuff. A door is the only way anything arrives or departs, and every door
> keeps a count. Compare the usual code, `x = f(neighbours)`: it writes a value without saying where the difference came
> from or went. Most leaks in models start there.

Some quantities can point either way. Momentum can be pushed left or right, so it may go below zero. Those are
declared **signed**, and a take never refuses on them. Stuff, warmth and memory are not signed.

### Try It Yourself

Starting from a = 6, b = 4, move 3 from b to a, then 8 from a to b. What do the places hold, and what does each move return?

*Answer:* after the first move a = 9 and b = 1, and it returns 3. The second asks a for 8 of its 9: a = 1, b = 9, and
it returns 8.

### Practice

1. Write the change "half of a's stuff goes to b" as a transfer. Where does the half go if a holds an odd amount?
2. Why does a refusal have a name, instead of being 0?
3. Which quantities in a pendulum are signed?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
P.held("stuff", "a") == 11 and P.held("stuff", "b") == 3
P.move("stuff", "b", "a", 99) == SHORT
P.books()
```
</details>
