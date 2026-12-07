# Unit 24: Two models of reality in one matrix

> **BIG QUESTION.** Throw a classical model of reality and a relational one into the same matrix, and meet them with
> the same seven contexts. Where does each clash with itself, and where do they cross each other?

The **classical** model is the substance picture James's framework argues against. It holds that properties have
values before measurement, those values ignore their context, there is one global now and one elapsed time, objects
have intrinsic identity, and energy is conserved globally. The **relational** model takes the framework's lines
instead: values are readings at a cut, order is relational, time is latches along a path, identity is a reading by a
stated relation, and the books close through counted doors. Both keep locality, free choice and the relativity principle.

A **context** lists every kind of structure that could underlie it, enumerates each kind completely, and checks every
structure against what was measured. A **clash core** is a set of commitments no fitting structure satisfies together,
while every smaller set is satisfied. Nothing in a core is judged by eye.

### Demonstration 1: the seven contexts, enumerated

```python
from relmech.bvm import contexts, MODELS
ctxs = contexts()
for c in ctxs:
    print("%-22s %s" % (c.name, c.observed))
    for k in c.kinds:
        k.decide()
        print("      %-36s %6d of %6d structures fit" % (k.name, k.fitting, k.count))
```

```text
Bell (CHSH)            CHSH S > 2
      local values                              0 of     16 structures fit
      values chosen knowing the settings     4096 of  65536 structures fit
      nonlocal values                          16 of    256 structures fit
      readings only                             5 of     81 structures fit
Peres-Mermin square    each context's product as measured
      one value per property                    0 of    512 structures fit
      values that depend on the context      4096 of 262144 structures fit
      readings only                          4096 of 262144 structures fit
Simultaneity           orders seen from 19 frames, v = -9/10 to 9/10
      a preferred frame                         1 of      1 structures fit
      one order, every frame equal              0 of      1 structures fit
      order relative to frame                   1 of      1 structures fit
Twins                  clocks read 10 and 8 at the meeting
      one duration                              0 of      1 structures fit
      latches per path                          1 of      1 structures fit
Ship of Theseus        A keeps 0 original planks, B keeps 10
      designate none                            1 of      1 structures fit
      designate A                               1 of      1 structures fit
      designate B                               1 of      1 structures fit
      designate A+B                             1 of      1 structures fit
      readings by relation                      1 of      1 structures fit
A collision            momentum 6, energy 36
      the run                                   1 of      1 structures fit
An expanding universe  a photon's energy 10 -> 5 as the scale doubles
      no door, nothing lost                     0 of      1 structures fit
      a door named 'expansion'                  1 of      1 structures fit
      no global books                           1 of      1 structures fit
```

In Bell's setting, none of the 16 tables of local pre-existing values reaches S above 2, while each way of dropping
one assumption has tables or readings that do. In the Peres–Mermin square, none of the 512 ways of giving each of nine
properties one value fits the measured products. The twins' clocks read 10 and 8, worked from the Minkowski interval
with v = 3/5, so no single duration fits. The ship's planks are counted, not assumed.

### Demonstration 2: the cores

```python
for m in ("classical", "relational", "joint"):
    keys = [k.key for k in MODELS[m]]
    print("==", m)
    for c in ctxs:
        cores, mu = c.cores(keys), c.mu_only(keys)
        if cores or mu:
            print("   %-22s cores %s%s" % (c.name, cores, "   survives only with a stamped door: %s" % mu if mu else ""))
```

```text
== classical
   Bell (CHSH)            cores [('F', 'L', 'R')]
   Peres-Mermin square    cores [('NC', 'R')]
   Simultaneity           cores [('G', 'P')]
   Twins                  cores [('T',)]
   Ship of Theseus        cores [('FM', 'I', 'M')]
   An expanding universe  cores [('E',)]
== relational
   An expanding universe  cores []   survives only with a stamped door: ['B']
== joint
   Bell (CHSH)            cores [('R', 'RV'), ('F', 'L', 'R')]
   Peres-Mermin square    cores [('NC', 'R'), ('R', 'RV')]
   Simultaneity           cores [('G', 'P'), ('G', 'RO')]
   Twins                  cores [('T',)]
   Ship of Theseus        cores [('I', 'RI'), ('FM', 'I', 'M')]
   An expanding universe  cores [('E',)]   survives only with a stamped door: ['B']
```

The classical model clashes with itself in six of the seven contexts. Each core is a known paradox:
- Bell's theorem: realism, locality and free choice;
- Kochen–Specker contextuality: realism and noncontextuality;
- relative simultaneity: the global now and the relativity principle;
- the twins: one elapsed time;
- the Ship of Theseus: intrinsic identity and both criteria;
- the expanding universe: global energy.

The relational model has no core anywhere. It pays once: in the expanding universe, its books close only by naming a
door, "expansion", after the fact. That is a stamped letter, a patch, and the matrix charges it.

Thrown together, the models cross in four places: realism against readings (twice), the global now against relational
order, and intrinsic identity against identity as a reading.

### Demonstration 3: where the clashes sit, by noun

```python
from collections import Counter
for m in ("classical", "joint"):
    keys = {k.key: k for k in MODELS[m]}
    load = Counter(n for c in ctxs for core in c.cores(keys) for k in core for n in keys[k].nouns)
    print("%-9s" % m, load.most_common(7))
```

```text
classical [('object', 5), ('property', 3), ('value', 3), ('time', 3), ('identity', 3), ('setting', 2), ('measurement', 2)]
joint     [('object', 9), ('value', 7), ('measurement', 6), ('property', 5), ('time', 5), ('identity', 5), ('relation', 4)]
```

In the classical model, "object" carries the most clash load: five memberships across the cores. It is the noun at
the crossing of realism, identity and both criteria. Reification shows up here as a reading: the most-anchored noun
is the one every paradox runs through.

![The joint web](figures/bvm_web.png)

> **WHY DOES THIS WORK?** Each paradox is a context whose structures cannot satisfy a set of writes at once. That is
> James's claim that every paradox presumes classicality, here as a count: every core found contains a classical
> commitment. But the count is only as good as the encoding. Which commitments, which nouns and which kinds of
> structure are this unit's choices, written down and sealed before the run. Two more limits: the relational model is
> consistent in Bell's setting, but it does not produce the quantum number (2√2) on its own; it needs the quantum rule
> for that. Consistent is not predictive. And one encoder is one witness.

### Try It Yourself

Plant realism into the relational model, beside its own "values are readings". Which contexts now clash for it?

*Answer:* Bell's and the Peres–Mermin square: realism and readings cannot both hold in any structure, and realism
brings Bell's own core with it (checked below). One reified commitment is enough to bring the paradoxes back.

### Practice

1. Why is {one elapsed time, latches per path} not a core in the joint model?
2. Which classical commitments never appear in a core, and why?
3. Encode the liar sentence as a context. What kinds of structure would it list?

<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>

```python
[c.cores([k.key for k in MODELS["relational"]]) for c in ctxs] == [[]] * 7
[c.key for c in ctxs if c.cores([k.key for k in MODELS["classical"]])] == ["bell", "pm", "simultaneity", "twins", "theseus", "expansion"]
ctxs[6].mu_only([k.key for k in MODELS["relational"]]) == ["B"]
do joint = [k.key for k in MODELS["joint"]]
do cross = {core for c in ctxs for core in c.cores(joint) if any(k in ("RV", "RO", "TL", "RI", "B") for k in core)}
cross == {("R", "RV"), ("G", "RO"), ("I", "RI")}
all(any(k in [x.key for x in MODELS["classical"] if x.model == "classical"] for k in core) for c in ctxs for core in c.cores(joint))
do planted = [k.key for k in MODELS["relational"]] + ["R"]
[c.key for c in ctxs if c.cores(planted)] == ["bell", "pm"]
```
</details>
