"""check: each claim with a planted fault that must make it fail. Never edited to pass."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import walk, clash
from walk import COINS, state_evolve, path_sum, readings, norm, Z
from plm import Run

def W1(plant=None):
    for C in COINS.values():
        for n in range(1, 11):
            st = {k: v for k, v in state_evolve(C, n, plant)[-1].items() if v != Z}
            if st != {k: v for k, v in path_sum(C, n).items() if v != Z}:
                return False
    return True

def W2(plant=None):
    return all(sum(norm(a) for a in state_evolve(C, n, plant)[-1].values()) == 25 ** n
               for C in COINS.values() for n in range(1, 11))

def REGIME(coin=None):
    C = coin or COINS["real"]
    for n in range(1, 9):
        ends = [(e, c) for e, c, w, f in walk.paths(C, n) if w != Z]
        R = readings(C, n)
        exp = n <= 2
        if (len(ends) == len(set(ends))) != exp or all(sq == norm(a) for k, a, sq, l in R.values()) != exp:
            return False
    return True

def W6b(runs=None):
    if runs is not None:
        clash.RUNS[:] = runs
    try:
        r = Run(clash.COMMITS, start="nouns").run([clash.exact(), clash.shares(), clash.ratio_zero()])
    finally:
        clash.RUNS[:] = [(name, n) for name in COINS for n in range(1, 9)]
    cut = {k: p.cut for k, p in r.p.items() if p.cut}
    return cut == {"EQ": ["exact"], "PROB": ["shares"], "SCH": ["ratiozero"], "PATHC": ["ratiozero"],
                   "ZERO": ["ratiozero"]} and r.decohered is None and r.books()

IDENT = [[(5, 0), (0, 0)], [(0, 0), (5, 0)]]
CHECKS = [("W1 sum over paths of step-ratio products = state evolved, n <= 10", W1, lambda: W1("bad_coin")),
          ("W2 books: sum |psi|^2 = 25^n", W2, lambda: W2("bad_coin")),
          ("R  paths one-to-one with slots and shares = state exactly for n <= 2, not from n = 3", REGIME, lambda: REGIME(IDENT)),
          ("W6b engine cuts EQ@exact, PROB@shares, SCH/PATHC/ZERO@ratiozero; no decoherence", W6b,
           lambda: W6b([(c, n) for c in COINS for n in (1, 2)]))]

if __name__ == "__main__":
    ok = True
    for name, fn, bad in CHECKS:
        g, b = fn(), bad()
        ok &= g and not b
        print("[%s] %s (%s)" % ("PASS" if g else "FAIL", name, "plant caught" if not b else "PLANT MISSED"))
    print("verdict", "PASS" if ok else "FAIL")
