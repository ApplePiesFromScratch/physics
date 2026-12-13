"""observers: one interferometer, four interpretations, and what each one's objects do to the readings.

Exact throughout: an amplitude is a Gaussian integer, a pair (re, im) of whole numbers; a weight is |a|², a whole
number; a share is a fraction. No floats, no angles, no independent variable: a run is a list of steps.

A state is a table {(path, marker): amplitude}. Steps:
  split(coin)   the photon's path through a splitter
  record        the marker flips when the path is 1 (marker ← marker xor path)
  erase         the marker through the balanced splitter (its which-path reading is no longer readable)
Readings: the weight at each (detector, marker reading), read once at the end.

Interpretations (each named object is listed with the step that uses it):
  U      no object: unitary steps, Born weights at the end
  C_d    observer at the detectors: collapse at the final reading
  C_m    observer at the marker: at `record`, collapse into one branch per marker reading, each carried on alone
  MW_n   worlds, counted: each nonzero component at the end is one world, counted once
  MW_w   worlds, weighted by |a|²
  RQM    facts relative to a system: relative to the marker, U's reading conditioned on the marker's reading
"""
from fractions import Fraction as F
import sys

def gmul(x, y): return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])
def gadd(x, y): return (x[0] + y[0], x[1] + y[1])
def norm(a): return a[0] * a[0] + a[1] * a[1]
Z = (0, 0)

B = [[(1, 0), (0, 1)], [(0, 1), (1, 0)]]          # balanced: (1, i; i, 1), scale 2
C = [[(3, 0), (0, 4)], [(0, 4), (3, 0)]]          # unbalanced: (3, 4i; 4i, 3), scale 25
COINS = {"balanced": B, "unbalanced": C}

def split(st, coin):
    out = {}
    for (p, m), a in st.items():
        for q in (0, 1):
            out[(q, m)] = gadd(out.get((q, m), Z), gmul(coin[q][p], a))
    return out

def record(st):
    return {(p, m ^ p): a for (p, m), a in st.items()}

def erase(st):
    out = {}
    for (p, m), a in st.items():
        for n in (0, 1):
            out[(p, n)] = gadd(out.get((p, n), Z), gmul(B[n][m], a))
    return out

SETUPS = {"S1": [], "S2": ["record"], "S3": ["record", "erase"]}

def steps(setup, coin):
    """the run: split, (record), split, (erase)"""
    s = [("split", coin)]
    if "record" in SETUPS[setup]:
        s.append(("record", None))
    s.append(("split", coin))
    if "erase" in SETUPS[setup]:
        s.append(("erase", None))
    return s

def apply(st, step):
    k, coin = step
    return split(st, coin) if k == "split" else record(st) if k == "record" else erase(st)

START = {(0, 0): (1, 0)}

def weights(st):
    w = {}
    for k, a in st.items():
        w[k] = w.get(k, 0) + norm(a)
    return {k: v for k, v in w.items() if v}

def U(setup, coin, plant=False):
    st = START
    for s in steps(setup, coin):
        st = apply(st, s)
    if plant:                                   # the PROB error: each path's weight added, squared before summing
        return prob_paths(setup, coin)
    return weights(st)

def prob_paths(setup, coin):
    """each path through the run carried alone and its |a|² added: squaring before summing"""
    paths = [(START, 1)]
    for s in steps(setup, coin):
        nxt = []
        for st, _ in paths:
            for k, a in apply(st, s).items():
                if a != Z:
                    nxt.append(({k: a}, 1))
        paths = nxt
    w = {}
    for st, _ in paths:
        for k, a in st.items():
            w[k] = w.get(k, 0) + norm(a)
    return {k: v for k, v in w.items() if v}

def C_d(setup, coin):
    """observer at the detectors: the collapse is the final reading, which is U's reading"""
    return U(setup, coin)

def C_m(setup, coin):
    """observer at the marker: at `record`, one branch per marker reading, each carried on alone"""
    branches = [START]
    for s in steps(setup, coin):
        nxt = []
        for st in branches:
            st = apply(st, s)
            if s[0] == "record":
                for m in (0, 1):
                    part = {k: a for k, a in st.items() if k[1] == m and a != Z}
                    if part:
                        nxt.append(part)
            else:
                nxt.append(st)
        branches = nxt
    w = {}
    for st in branches:
        for k, v in weights(st).items():
            w[k] = w.get(k, 0) + v
    return w

def MW_n(setup, coin):
    """worlds counted: each nonzero component at the end is one world"""
    st = START
    for s in steps(setup, coin):
        st = apply(st, s)
    return {k: 1 for k, a in st.items() if a != Z}

def MW_w(setup, coin):
    """worlds weighted by |a|²: the weight is the amplitude's relation, not the world's count"""
    return U(setup, coin)

def RQM(setup, coin):
    """relative to the marker: U's reading conditioned on each marker reading, as shares"""
    w = U(setup, coin)
    out = {}
    for m in (0, 1):
        tot = sum(v for k, v in w.items() if k[1] == m)
        if tot:
            for d in (0, 1):
                out[(d, m)] = F(w.get((d, m), 0), tot)
    return out

def shares(w):
    t = sum(w.values())
    return {k: F(v, t) for k, v in w.items()}

def conditioned(w):
    out = {}
    for m in (0, 1):
        tot = sum(v for k, v in w.items() if k[1] == m)
        if tot:
            for d in (0, 1):
                out[(d, m)] = F(w.get((d, m), 0), tot)
    return out

def detectors(w):
    """pooled over the marker: the detector shares a reader without the marker's record sees"""
    t = sum(w.values())
    return tuple(F(sum(v for k, v in w.items() if k[0] == d), t) for d in (0, 1))

# --- kill lines ---------------------------------------------------------------------------------------------------

def O1(plant=False):
    s1 = shares(U("S1", B, plant))
    s2 = detectors(U("S2", B, plant))
    s3 = U("S3", B, plant)
    fringes = all(min(conditioned(s3).get((d, m), 0) for d in (0, 1)) == 0 for m in (0, 1))
    return (s1.get((0, 0), 0) == 0 and s1.get((1, 0)) == 1, s2 == (F(1, 2), F(1, 2)),
            fringes and detectors(s3) == (F(1, 2), F(1, 2)))

def every(f, g):
    return all(shares(f(s, c)) == shares(g(s, c)) for s in SETUPS for c in COINS.values())

def O2():
    return every(C_d, U)

def O3():
    same12 = all(shares(C_m(s, c)) == shares(U(s, c)) for s in ("S1", "S2") for c in COINS.values())
    differ3 = all(shares(C_m("S3", c)) != shares(U("S3", c)) for c in COINS.values())
    return same12, differ3

def O4():
    differs = any(shares(MW_n(s, C)) != shares(U(s, C)) for s in SETUPS)
    return every(MW_w, U), differs

def O5():
    return all(RQM(s, c) == conditioned(U(s, c)) for s in SETUPS for c in COINS.values())

OBJECTS = [
    # (interpretation, object, placement its users make?, the reading with the object, the relational stand-in)
    ("Copenhagen", "observer collapsing at the detectors", True, C_d, U),
    ("Copenhagen", "observer collapsing at an erasable marker", False, C_m, U),
    ("Many Worlds", "worlds, weighted", True, MW_w, U),
    ("Many Worlds", "worlds, counted", False, MW_n, U),
    ("Rovelli", "facts relative to the marker", True, lambda s, c: RQM(s, c), lambda s, c: conditioned(U(s, c))),
]

def census():
    rows = []
    for interp, obj, users, f, g in OBJECTS:
        moved = [(s, n) for s in SETUPS for n, c in COINS.items()
                 if (f(s, c) if interp == "Rovelli" else shares(f(s, c))) != (g(s, c) if interp == "Rovelli" else shares(g(s, c)))]
        rows.append((interp, obj, users, moved))
    return rows

def O6():
    rows = census()
    at_users = all(not moved for _, _, users, moved in rows if users)
    elsewhere_wrong = all(moved for _, _, users, moved in rows if not users)
    return at_users, elsewhere_wrong

def main():
    print("readings (shares of the total weight; key (detector, marker))")
    for n, c in COINS.items():
        for s in SETUPS:
            print(f"  {n:10s} {s}  U {fmt(shares(U(s, c)))}")
            print(f"  {'':10s} {'':2s}  C_m {fmt(shares(C_m(s, c)))}   MW_n {fmt(shares(MW_n(s, c)))}")
    print("\nscaffolding census: does the object move a reading when replaced by its relational content?")
    for interp, obj, users, moved in census():
        tag = "users' placement" if users else "not where users place it"
        print(f"  {interp:12s} {obj:44s} [{tag}]  " + ("moves nothing" if not moved else
              "moves " + ", ".join(f"{s}/{n}" for s, n in moved)))
    res = {"O1": O1(), "O2": O2(), "O3": O3(), "O4": O4(), "O5": O5(), "O6": O6()}
    print()
    for k, v in res.items():
        ok = all(v) if isinstance(v, tuple) else v
        print(f"  {k}: {'held' if ok else 'KILLED'}  {v}")
    p = O1(plant=True)
    print(f"  plant (squares before summing) against O1: {'caught' if not all(p) else 'MISSED'}  {p}")
    good = all(all(v) if isinstance(v, tuple) else v for v in res.values()) and not all(p)
    print("ALL PASS" if good else "FAIL")
    return 0 if good else 1

def fmt(d):
    return "{" + ", ".join(f"{k[0]}{k[1]}:{v}" for k, v in sorted(d.items())) + "}"

if __name__ == "__main__":
    sys.exit(main())
