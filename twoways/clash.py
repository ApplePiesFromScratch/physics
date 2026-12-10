"""clash: the two formulations as commitments on the PL engine (plm.py, kernel pl/PROCESS.py unchanged).
Contexts are built from runs of walk.py, except where marked cited."""
from fractions import Fraction as F
from record.bvm import Commitment as C, Kind, Context
from plm import Run
from walk import COINS, state_evolve, path_sum, readings, norm, Z

COMMITS = [
    C("SCH", "state", "A state is primary; the Hamiltonian, the value of a rate at a vanishing interval, drives change",
      ["state", "hamiltonian", "rate", "interval", "change"]),
    C("SCHR", "state", "A state is primary; its change over finite steps is given by a rule with a proven bound",
      ["state", "step", "rule"]),
    C("PATH", "config", "Configurations between boundary readings are primary; a state is their summary",
      ["configuration", "boundary", "ratio", "summary"]),
    C("PATHC", "config", "The continuum path integral: a sum over paths normalised per vanishing slice",
      ["path", "measure", "slice", "normalisation"]),
    C("PATHR", "config", "Finite slicing: a sum over finitely many paths of products of step ratios",
      ["path", "slice", "ratio"]),
    C("EQ", "asserted", "Equal outputs make the primitives one and the same", ["output", "primitive", "identity"]),
    C("PROB", "mixed", "Each path carries its own share of the total; a slot holds the sum of its paths' shares",
      ["path", "share", "slot", "total"]),
    C("STEP", "pl", "The one-step ratio between boundary configurations is primary; states and generators are readings",
      ["step", "ratio", "boundary", "reading"]),
    C("ZERO", "junk", "A ratio to zero is a value", ["ratio", "zero", "value"]),
    C("THETA", "pl", "A ratio to zero is theta: no anchor in that slot", ["ratio", "zero", "anchor"]),
]

RUNS = [(name, n) for name in COINS for n in range(1, 9)]


def exact():
    def agree1(s):
        Cn, n = COINS[s[0]], s[1]
        st = {k: v for k, v in state_evolve(Cn, n)[-1].items() if v != Z}
        ps = {k: v for k, v in path_sum(Cn, n).items() if v != Z}
        return st == ps and sum(norm(a) for a in st.values()) == 25 ** n
    def same_primitive1(s):          # outputs match one-to-one: each path ends in its own slot (the primitives stay two types)
        ends = [(e, c) for e, c, w, f in __import__("walk").paths(COINS[s[0]], s[1]) if w != Z]
        return len(ends) == len(set(ends))
    family = lambda: iter([RUNS])     # a universal commitment meets the whole family at once
    agree = lambda fam: all(agree1(s) for s in fam)
    same_primitive = lambda fam: all(same_primitive1(s) for s in fam)
    return Context("exact", "One finite walk read both ways", "paths = state, books 25^n, n 2..8",
        [Kind("two primitives, one output", {"SCHR": True, "PATH": True, "PATHR": True, "STEP": True, "EQ": False},
              family, agree),
         Kind("one primitive", {"EQ": True}, family, same_primitive)])


def shares():
    def table():
        yield [readings(COINS[name], n) for name, n in RUNS]
    return Context("shares", "Slot readings", "apparatus slot counts follow |sum a|^2 (cited: Born rule)",
        [Kind("amplitudes summed, then squared", {"PROB": False, "PATH": True, "SCHR": True}, table, lambda R: True),
         Kind("paths' own shares summed", {"PROB": True, "PATH": True, "SCHR": True}, table,
              lambda Rs: all(sq == norm(a) for R in Rs for k, a, sq, l in R.values()))])


def ratio_zero():
    cands = [(a, v) for a in range(1, 10) for v in [F(p, q) for p in range(-20, 21) for q in range(1, 6)]]
    return Context("ratiozero", "A ratio whose anchor is zero", "no value v in V has v * 0 = a for a != 0",
        [Kind("the slot holds a value", {"ZERO": True, "THETA": False, "SCH": True, "PATHC": True},
              lambda: iter(cands), lambda s: s[1] * 0 == s[0]),
         Kind("the slot is theta", {"ZERO": False, "THETA": True, "SCH": False, "PATHC": False,
                                    "SCHR": True, "PATHR": True, "STEP": True},
              lambda: iter([None]), lambda s: True)])


CTXS = [exact(), shares(), ratio_zero()]

def regime():
    """per n: does each path end in its own slot, and do paths' own shares equal the state reading?"""
    out = []
    for n in range(1, 9):
        ends = [(e, c) for e, c, w, f in __import__("walk").paths(COINS["real"], n) if w != Z]
        R = readings(COINS["real"], n)
        out.append((n, len(ends) == len(set(ends)), all(sq == norm(a) for k, a, sq, l in R.values())))
    return out


if __name__ == "__main__":
    print("regime (n, one-to-one, shares = state):", regime())
    for start in ("nouns", "uniform"):
        r = Run(COMMITS, start=start).run(CTXS)
        s = r.summary()
        print(start, "meta", s["meta"], "decohered", s["decohered"], "books", s["books"])
        for e in r.log:
            print("  %-10s cores %s reconfigured %s theta %s" % (e["context"], e["cores"], e["reconfigured"], e["theta"]))
        print("  carried everywhere:", sorted(k for k, p in r.p.items() if not p.cut))
