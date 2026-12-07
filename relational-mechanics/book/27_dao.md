# Unit 27: The Daodejing, in its own syntax

> **BIG QUESTION.** Can lines written about 2,400 years ago, in classical Chinese, go into the matrix as they stand?
> And does reading them whole, or in pieces, change what survives?

The commitments are entered in the received text, each with a plain gloss:

- 道可道，非常道；名可名，非常名。(Daodejing 1) A way that can be told is not the constant way; a name that can be
  named is not the constant name.
- 有無相生，難易相成，長短相形，高下相傾。(Daodejing 2) Having and not-having give rise to each other, hard and easy
  complete each other, long and short shape each other, high and low lean on each other.
- 天之道，損有餘而補不足。人之道則不然，損不足以奉有餘。(Daodejing 77) Heaven's way takes from excess to supply lack.
  The human way is not so: it takes from lack to serve excess.

The fixed reading in this domain is the Analects' 正名, rectifying names: 名不正，則言不順；言不順，則事不成。(Analects
13.3) If names are not rectified, speech does not accord, and affairs fail. It is Confucius, not Laozi. It stands here
because it is the classical statement of one name, one fixed reality.

### Demonstration 1: names

```python
from relmech.domains import blocks, DOMAINS
B = blocks()
dao = {k.key: k for k in DOMAINS["dao"]}
for c in B["dao"][:2]:
    print("%-28s %-74s cores %s" % (c.name, c.observed, c.cores(dao)))
```

```text
長短相形: one rod, two sets      the rod of 5 is longest among 2, 3, 5 and shortest among 5, 8, 9           cores [('Z_ZHENGMING',)]
名可名: one name, two operations AND as product and as min split at (1/2, 1/2) on V3                        cores [('Z_ZHENGMING',)]
```

長短相形: the rod of 5 is the longest of 2, 3, 5 and the shortest of 5, 8, 9. A name fixed to the rod cannot be both, so
正名 fails. Long and short read by contrast holds. 名可名，非常名: Unit 23's AND names two operations that agree on two
letters and split on three. One name, one operation fails there too. The constant name is the one no context can
split; any name that can be named is a reading at its cut.

### Demonstration 2: one line, read whole or in halves

```python
from relmech.domains import tanks, INCOME_TOP10
print("two tanks, 900 and 100, settle to", tanks())
print("US top 10 % income share:", INCOME_TOP10)
for c in B["dao"][2:]:
    print("%-24s cores %s" % (c.name, c.cores(dao)))
```

```text
two tanks, 900 and 100, settle to (503, 497)
US top 10 % income share: {1980: 35, 2016: 47}
天之道: two tanks           cores [('D77_HUMAN',)]
人之道: income shares       cores [('D77_HEAVEN',)]
```

Two tanks joined by a pipe level out: heaven's way. Income shares concentrate: from under 35 % in 1980 to about 47 %
in 2016 for the top tenth in the US (World Inequality Database): the human way. Lift the first half of chapter 77 out
and read it as a law for everything, and it fails on incomes. Lift the second half out the same way, and it fails on
the tanks. Read as written, both halves together with 人之道則不然, "the human way is not so", the line clashes
nowhere. The text already holds both readings at their cuts. Excerpting it is what reified it.

> **WHY DOES THIS WORK?** Classical Chinese leaves the relation implicit and the reader supplies the cut, so these
> lines were already written as readings rather than as definitions. 正名 asks the opposite: fix the name and make
> reality accord. The matrix does not prefer Laozi to Confucius. It only finds that the fixed name meets a context it
> cannot fit, and the relational lines meet none of these. Seven contexts is one small witness. 為學日益，為道日損
> (Daodejing 48): learning adds every day, the way subtracts every day. Unit 28 shows the matrix's own evolution going
> by subtraction.

### Try It Yourself

Add chapter 77's first half to the tanks context only, never to incomes. Does it still fail?

*Answer:* no. Restricted to natural flows, heaven's way fits the tanks (checked below). What failed was the reading
of a half-line as a law for everything, not the half-line.

### Practice

1. Encode 反者道之動 (Daodejing 40: reversal is the movement of the way) as a commitment. Which earlier unit gives it a
   context?
2. Why is 正名 tagged "classical" here, when Confucius is not a substance philosopher?
3. Read 知者不言，言者不知 (Daodejing 56) as a claim about the matrix. What would it predict?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
B["dao"][0].cores(dao) == [("Z_ZHENGMING",)] and B["dao"][1].cores(dao) == [("Z_ZHENGMING",)]
B["dao"][2].cores(dao) == [("D77_HUMAN",)] and B["dao"][3].cores(dao) == [("D77_HEAVEN",)]
all("D77" not in core for c in B["dao"] for core in c.cores(dao))
tanks() == (503, 497)
"D77_HEAVEN" not in {k for core in B["dao"][2].cores(["D77_HEAVEN"]) for k in core}
```
</details>
