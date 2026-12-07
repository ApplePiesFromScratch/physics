# Unit 19: One pattern, everywhere, and how to code any model with it

> **BIG QUESTION.** A spring, a slime mold, a message finding its way home and a stirred cup were all built the same
> way. What is that way, written as a recipe?

| | held in places | the trades (one take, one give) | doors | books | theta / wall | readings at a cut |
|---|---|---|---|---|---|---|
| spring (9) | momentum | spring: momentum by stretch | wall | momentum | | the kept quantity; energy |
| meeting (10) | momentum | the handed amount | | momentum | | kinetic |
| pattern flux (7) | field, loaded history | take, vent, reconfigure | | field + every L = G0 | THETA: reconfigure | who is served most |
| slime mold (12) | path memory | lay, forget | laid, forgotten, cut | memory | below theta: a wall | rooms, path share |
| field (13) | distance reading | the flood, ring by ring | | | unreached: no way | the walk |
| shared work (14) | calls, thresholds | take a job, learn | arrivals | offered = done + waiting + in hand | call against threshold | specialists |
| evidence (15) | reach per way | lay on an answer, halve on silence, fade | | sent = delivered + swallowed | below theta: costs more | messages by way |
| air (16–18) | stuff, momentum | PUSH, DRAG, MOVE | wall, spoon | stuff, momentum | | front, turning |

Every row is the same recipe:

1. **Choose the places and what each holds.** Only quantities that are traded. Nothing that is a comparison.
2. **Write every change as a trade** (`move`) **or a counted door** (`enter`, `leave`). Never `assign`.
3. **Write the books**, and check them every latch.
4. **Choose the order of trades within a latch**, and read all trades from the latch as it was found. The order is
   part of the rule (Units 9 and 17).
5. **Name the thresholds** where a reading becomes a wall or a refusal.
6. **Read nouns at stated cuts**, and never feed a reading back into a rule.
7. **Plant a fault for each check**, and write kill lines before reading results (Unit 20).

### Demonstration 1: a model this book has not built, in a dozen lines

Warmth along a metal rod. The left end is held warm by a heater, through a door. Each latch, neighbours trade warmth by
a share of their difference.

```python
rod = Places(["warmth"])
for i in range(12): rod.put("warmth", i, 0)
for n in range(1, 3001):
    rod.enter("warmth", 0, 40, "heater")                      # a door: the heater puts 40 in at the left end
    gaps = [(rod.held("warmth", i) - rod.held("warmth", i + 1)) // 4 for i in range(11)]   # read the latch as found
    for i, g in enumerate(gaps): rod.move("warmth", i, i + 1, g)                          # then hand on, one take, one give
    rod.leave("warmth", 11, rod.held("warmth", 11) // 4, "cold end")                       # a door: the right end loses a share
print("warmth along the rod after 3000 latches:", [rod.held("warmth", i) for i in range(12)])
print("books:", rod.books(), "| heater gave", rod.entered["warmth"]["heater"], "| cold end took", rod.left["warmth"]["cold end"])
```

```text
warmth along the rod after 3000 latches: [1840, 1720, 1560, 1400, 1240, 1080, 920, 760, 600, 440, 280, 120]
books: True | heater gave 120000 | cold end took 108040
```

The rod settles to a slope, warm at the heater and cool at the far end. Its books close exactly. The recipe needed no
new idea: places, trades, two doors, one book.

> **WHY DOES THIS WORK?** Because physics here was never a set of equations about things. It was always places, trades
> and readings. Once a quantity is written as held and traded, its books are forced. The model's only freedom is in its
> stated choices: the shares, the order and the thresholds. It evolves under constraint: change a share and the
> pattern reconfigures, with the books still closed.

### Try It Yourself

Once the rod has settled, how much does the cold end take in one latch?

*Answer:* 40, exactly what the heater gives. Settled means nothing in the rod changes from latch to latch, so by the
books, what enters must equal what leaves. Before that, the rod was filling: the heater gave 120,000 in all, the cold
end took 108,040, and the rod holds the other 11,960 (checked below).

### Practice

1. Write a model of salt diffusing between two tanks joined by a pipe, with the recipe.
2. Which column of the table is never stored?
3. Add a second quantity to the rod (dye carried by the warmth). What new books are needed?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
rod.books()
all(rod.held("warmth", i) >= rod.held("warmth", i + 1) for i in range(11))
do before = rod.left["warmth"]["cold end"]
do rod.enter("warmth", 0, 40, "heater"); g2 = [(rod.held("warmth", i) - rod.held("warmth", i + 1)) // 4 for i in range(11)]
do for i, g in enumerate(g2): rod.move("warmth", i, i + 1, g)
do rod.leave("warmth", 11, rod.held("warmth", 11) // 4, "cold end")
rod.left["warmth"]["cold end"] - before == 40 and rod.total("warmth") == 11960
```
</details>
