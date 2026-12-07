# Unit 12: The slime mold, digitized

> **BIG QUESTION.** A slime mold with no brain lays down networks that link its food. What does it take to grow a
> network, in this physics?

This unit's network has a lineage:
1. **`slime_lab.html`**: James Pugmire's bidirectional rules for *Physarum*.
2. **MOLD**: those rules in whole numbers on an ESP32-C3. It has food, a forward signal spreading from the food, a
   return signal from cells giving back, energy, and path memory. With the food gone, a MOLD dish goes through four
   stages:
   - **fed:** tubes run between the drops;
   - **worm:** the mold draws into one filament;
   - **network:** below 65 % energy the return flow stops, and the mold opens into a cellular network across the dish;
   - **end.**
3. **LACE**: what is left in the network stage, taken on its own. Four rules:
   1. walk straight;
   2. lay memory where you stand;
   3. memory forgets;
   4. memory below theta reads as a wall, so turn away.

The question LACE asked was whether those leftovers are enough. They are, and theta is the part that does it.

### Demonstration 1: the network, with theta and without

```python
from relmech.network import Lace
def run(use_theta):
    L = Lace(W=64, H=32, walkers=330, R=900, use_theta=use_theta)
    books = all(L.step() is None and L.books() for _ in range(400))
    return L, books
with_t, b1 = run(True)
without, b2 = run(False)
def rooms(L):
    W, H = L.W, L.H; seen = set(); sizes = []
    for s in range(W * H):
        if s in seen or L.mem[s] >= L.theta: continue
        st = [s]; seen.add(s); n = 0
        while st:
            i = st.pop(); n += 1; x, y = i % W, i // W
            for j in ((y % H) * W + (x + 1) % W, (y % H) * W + (x - 1) % W, ((y + 1) % H) * W + x, ((y - 1) % H) * W + x):
                if j not in seen and L.mem[j] < L.theta: seen.add(j); st.append(j)
        sizes.append(n)
    return sizes
for name, L in (("with theta", with_t), ("without theta", without)):
    z = rooms(L)
    print("%-14s path %2d%%  rooms (20+ dots) %d  specks (under 4) %3d  largest %d" % (name, 100 * sum(c >= L.theta for c in L.mem) // (64 * 32),
          sum(1 for v in z if v >= 20), sum(1 for v in z if v < 4), max(z) if z else 0))
print("books on every one of 400 latches, both runs:", b1 and b2)
```

```text
with theta     path 38%  rooms (20+ dots) 7  specks (under 4)   4  largest 468
without theta  path 91%  rooms (20+ dots) 0  specks (under 4) 106  largest 10
books on every one of 400 latches, both runs: True
```

### Demonstration 2: the ground, drawn (# path, . wall)

```python
for y in range(0, 32, 2):
    print("".join("#" if with_t.at(x, y) >= with_t.theta else "." for x in range(64)))
```

```text
#...#.#.#..............#...........######............##.####....
#...##..#..............#..........#####...............######....
#...##..#..............#........#######................#######..
#...##..#..............#.....#########..................####....
#.#.###.#..............#..#######.####..................####....
#...#.#.#.............#########...####...................###....
#...#####.........###########....#####....................###...
#...#.####....########.#..........####....................####..
#...#...###########....#...........###....................#####.
#...#.##########.......#...........####...................######
###############........#...........####...................######
##################.###.#............####..................######
##################################..#####.................######
#...#...#..............#...#####################################
#...#..##..............#............###################..####...
#...#...#..............#............#########...#######..###....
```

With theta, walkers turn away from forgotten ground. Their own traffic then keeps some paths remembered and lets the
rest fall below theta. The result is rooms walled by forgetting, joined by paths kept by use. Without theta, walkers
never turn: memory is laid everywhere they wander and fades everywhere else, which leaves a haze of specks.

> **WHY DOES THIS WORK?** Laying is a transfer into the ground (door "laid") and forgetting is a transfer out (door
> "forgotten"). The books close: start + laid = held + forgotten + cut. Theta adds one comparison, too little memory
> reads as a wall, and that comparison couples each walker to everyone's history. A path is a loaded history kept
> stable by its own use. A wall is history that was not renewed. Neither is stored as a thing.

### What was tried and did not work

Food that only **lays memory** around itself does not draw tubes between the drops here. With three drops on a 64 ×
32 grid:
- at R = 900, no two were linked by path even with food;
- at R = 1311, two were linked with no food at all.

In MOLD, a **forward signal** spreads from the food, and that is what leads the cells. This small library does not
model it. The fed stage belongs to `mold.ino`, not to this unit. Saying so is part of the method (guide 23, #32: say
what was tried, and how it failed).

### Try It Yourself

Raise R (forget faster). Do the rooms get bigger or smaller?

*Answer:* bigger, and fewer. Here, R = 700 gives 11 rooms of mean size 47, R = 900 gives 7 of 172, and R = 1311
gives 2 of 873 (checked below). LACE's own table on the chip shows the same: a decay bar of 15 gave 43 cells of 113
dots, and 100 gave 12 cells of 1,112. Faster forgetting leaves only the busiest paths above theta.

### Practice

1. Which of LACE's four rules is a transfer, which is a reading, and which is a choice?
2. Why does a haze form without theta?
3. Write the books for path memory with a hand that cuts holes.

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
b1 and b2
max(rooms(with_t)) >= 100 and sum(1 for v in rooms(without) if v >= 20) == 0
do big = {}
do for R in (700, 900, 1311):
do     L = Lace(W=64, H=32, walkers=330, R=R)
do     for _ in range(400): L.step()
do     z = [v for v in rooms(L) if v >= 20]; big[R] = (len(z), sum(z) // max(len(z), 1))
big[700][0] > big[900][0] > big[1311][0] and big[700][1] < big[900][1] < big[1311][1]
```
</details>
