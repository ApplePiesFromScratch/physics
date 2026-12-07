# Unit 26: Five more domains in the matrix

> **BIG QUESTION.** Biology, electronics, psychology, computing and economics each have a fixed reading (a property
> held by a thing, one value, one ranking) and a relational one. Feed them all into the matrix. What fails, where,
> and is it the same failure each time?

Each context below rests on a measurement or an exact computation:
- **Biology.** Labrador coat colour, where the E gene masks the B gene. Hawk and dove at two population mixes (V = 2,
  C = 4, after Maynard Smith). A ring of five populations, each breeding with its neighbours while the two ends do not.
- **Electronics.** A silicon diode at 1 mA and 10 mA, about 60 mV per tenfold current. A slow edge read against TTL
  thresholds of 0.8 V and 2.0 V.
- **Psychology.** A decoy, where adding a worse copy of B turns a choice of A into a choice of B (Huber, Payne and
  Puto, 1982). Loftus and Palmer's crash film (1974): the mean speed estimate was 40.8 mph after "smashed" and 31.8
  after "contacted", and 16 of 50 people asked with "smashed" recalled broken glass that was never shown, against 6 of
  50 controls. Tversky and Kahneman's two frames (1981): 72 % chose the sure programme when it was framed as lives
  saved, and 22 % when the same programme was framed as deaths.
- **Computing.** 200 + 100 in 8 and 32 bits. Associativity in IEEE doubles. A program asked about itself.
- **Economics.** Water and diamonds, stylized. Compounding at 2.3 % a year against all the sunlight reaching Earth,
  following Murphy's estimate that an hour of sunlight is about a year of present use.
- **Controls.** A circuit node, and double entry.

### Demonstration 1: every context, enumerated

```python
from relmech.domains import blocks, DOMAINS
B = blocks()
dom = {k.key: k for v in DOMAINS.values() for k in v}
for name in ("biology", "electronics", "psychology", "computing", "economics"):
    for c in B[name]:
        print("%-12s %-30s %-48s cores %s" % (name, c.name, c.observed[:48], c.cores(dom)))
```

```text
biology      Labrador coat colour           ee is yellow whatever B; E with B black, with b  cores [('B_GENE',)]
biology      Hawk and dove                  hawk does better at 1/4 hawks, dove at 3/4       cores [('B_FIT',)]
biology      A ring of populations          each breeds with its neighbours; the ends do not cores [('B_KIND',)]
electronics  A diode at two currents        600 mV at 1 mA, 660 mV at 10 mA                  cores [('E_R',)]
electronics  A slow logic edge              0.2 V, 1.4 V, 3.1 V against TTL thresholds       cores [('E_BIT',)]
electronics  A circuit node                 3 mA and 5 mA in, 8 mA out                       cores []
psychology   A decoy                        A over B as a pair; B once a worse copy of B is  cores [('P_RANK',)]
psychology   Recalling a crash              40.8 mph after 'smashed', 31.8 after 'contacted' cores [('P_STORE',)]
psychology   Two frames, one choice         72 % chose the sure programme framed as lives sa cores [('P_INV',)]
computing    200 + 100 on two machines      44 in 8 bits, 300 in 32 bits                     cores [('C_VAL',)]
computing    Adding in IEEE doubles         (0.1+0.2)+0.3 = 0.6000000000000001, 0.1+(0.2+0.3 cores [('C_ASSOC',)]
computing    A program asked about itself   d halts exactly when the decider says it loops   cores [('C_DEC',)]
economics    Water and diamonds             water matters more, diamonds cost more (stylized cores [('X_VAL',)]
economics    Compounding at 2.3 %           passes all sunlight reaching Earth after 400 yea cores [('X_GROW',)]
economics    Double entry                   debits 40 + 60, credit 100                       cores []
```

Every fixed reading fails, and each fails alone:
- additive genes cannot give the coat table, in any of 625 integer effect sizes;
- no fixed ranking of hawk and dove fits both mixes;
- none of the 52 ways of sorting five populations into classes makes "breeds with" a class;
- one resistance cannot fit the diode, and a 0-or-1 cannot fit 1.4 V;
- none of the 6 fixed rankings fits the decoy;
- none of 41 stored speeds fits both recalls, and storage alone cannot add glass;
- one value cannot be both 44 and 300, and the doubles do not associate;
- a total decider gives a wrong answer about the program built from it;
- price does not follow usefulness, and compounding at 2.3 % passes all the sunlight after 400 years.

No relational reading fails, and the controls hold for both.

### Demonstration 2: where the failures sit, two ways

```python
from collections import Counter
from relmech.bvm import Commitment
from relmech.domains import auto_nouns
ctxs = [c for cs in B.values() for c in cs]
hand = Counter(n for c in ctxs for core in c.cores(dom) for k in core for n in dom[k].nouns)
auto = {k: Commitment(k, v.model, v.text, auto_nouns(v)) for k, v in dom.items()}
mech = Counter(n for c in ctxs for core in c.cores(auto) for k in core for n in auto[k].nouns)
print("nouns chosen by hand:      ", hand.most_common(5))
print("nouns taken from the gloss:", mech.most_common(5))
```

```text
nouns chosen by hand:       [('property', 6), ('value', 6), ('identity', 3), ('rule', 3), ('ranking', 2)]
nouns taken from the gloss: [('fixed', 3), ('property', 2), ('ranking', 2), ('choice', 2), ('reads', 2)]
```

With nouns chosen by hand, "property" and "value" each carry 6 clashes: the same two anchors fail in every domain.
With nouns taken mechanically from each gloss's own words, the top word is "fixed", because the encoder wrote "fixed"
into the glosses. The kill line said it would be property, value, identity or name, and it failed. The
encoder's wording is itself a biased vector, and the matrix reads it back.

> **WHY DOES THIS WORK?** In physics (Unit 24), classical commitments failed only in combination: realism with
> locality and free choice. Here each fixed reading fails on its own, because each context offers two kinds: the fixed
> reading and the relational one. That is thinner than physics' contexts, and it is a limit of this encoding, not a
> finding about the domains. What does carry across is the signature: the commitment that fails is the one that puts a
> value on a thing, whether a gene's effect, a part's resistance, a preference, a memory, an expression or a price.

### Try It Yourself

Run the census over all 5,040 orders of the seven domain blocks, Part VI's physics included as one block. How many
end states, and does "values are readings" end at the same strength every time?

*Answer:* one end state, but not one strength. "Values are readings" ends between 370 and 394 depending on the order,
because the fixed commitments it shares nouns with fall at different moments. The verdict is order-free, and the
weights are not (checked below).

### Practice

1. Which context would you add to biology to give it a core of two commitments?
2. The diode's two readings differ by a factor of 9. What would the relational reading say at 100 mA?
3. Why can storage alone not produce the glass?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
all(c.cores(dom) == [] for c in B["electronics"] if c.key == "node") and all(c.cores(dom) == [] for c in B["economics"] if c.key == "ledger")
[c.cores(dom) for c in B["biology"]] == [[("B_GENE",)], [("B_FIT",)], [("B_KIND",)]]
[c.cores(dom) for c in B["computing"]] == [[("C_VAL",)], [("C_ASSOC",)], [("C_DEC",)]]
[k.count for k in B["biology"][0].kinds][0] == 625 and B["biology"][2].kinds[0].count == 52 and B["psychology"][1].kinds[0].count == 41
hand["property"] == 6 and hand["value"] == 6 and mech.most_common(1)[0][0] == "fixed"
do from relmech.bvm import contexts
do from relmech.domains import block_census, all_commitments, solar_wall
do phys = contexts()
do ends, st, books = block_census(all_commitments(), B, phys)
len(ends) == 1 and books and min(s["RV"] for s in st) == 370 and max(s["RV"] for s in st) == 394
solar_wall() == 400
```
</details>
