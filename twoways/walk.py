"""walk: one finite quantum walk read two ways, exactly. Amplitudes are Gaussian integers (a, b) = a + b i, scaled by 5^n
(the coin is 1/5 of an integer matrix), so nothing leaves V.

  state reading (Schroedinger's order): a state is primary; one step U = shift . coin acts on it, n times.
  path reading (the path integral's order): a path is the coin sequence between the boundary readings (start site 0,
  coin 0; end site); its weight is the product of its step ratios; the state is the summary: the sum over paths.
Alphabets: the same enumeration under Boolean (or, and), nonnegative counting (+, x), amplitudes (+, x) in Z[i],
and load (min, +)."""
from itertools import product

COINS = {"real": [[(3, 0), (4, 0)], [(4, 0), (-3, 0)]], "complex": [[(3, 0), (0, 4)], [(0, 4), (3, 0)]]}


def gmul(x, y): return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])
def gadd(x, y): return (x[0] + y[0], x[1] + y[1])
def norm(x): return x[0] * x[0] + x[1] * x[1]
Z = (0, 0)


def state_evolve(C, n, plant=None):
    """psi[(site, coin)] after n steps; coin applied, then coin 0 moves left, coin 1 right."""
    psi = {(0, 0): (1, 0)}
    out = [dict(psi)]
    for step in range(n):
        new = {}
        for (s, c), a in psi.items():
            for c2 in (0, 1):
                w = C[c2][c]
                if plant == "bad_coin" and step == 1 and c2 == 0 and c == 0:
                    w = (4, 0)
                s2 = s - 1 if c2 == 0 else s + 1
                new[(s2, c2)] = gadd(new.get((s2, c2), Z), gmul(w, a))
        psi = new
        out.append(dict(psi))
    return out


def paths(C, n):
    """every coin sequence c1..cn from c0 = 0: (end site, end coin, weight as product of step ratios, load)"""
    for seq in product((0, 1), repeat=n):
        w, c, s, flips = (1, 0), 0, 0, 0
        for c2 in seq:
            w = gmul(C[c2][c], w)
            flips += c2 != c
            c, s = c2, s + (1 if c2 else -1)
        yield s, c, w, flips


def path_sum(C, n):
    tot = {}
    for s, c, w, _ in paths(C, n):
        tot[(s, c)] = gadd(tot.get((s, c), Z), w)
    return tot


def readings(C, n):
    """per end slot: number of paths reaching it, |sum a|^2 (state reading), sum |a|^2 (paths read alone), least flips"""
    r = {}
    for s, c, w, f in paths(C, n):
        if w == Z:                  # a zero step ratio: no anchor in that slot, not a path
            continue
        k, amp, sq, least = r.get((s, c), (0, Z, 0, None))
        r[(s, c)] = (k + 1, gadd(amp, w), sq + norm(w), f if least is None else min(least, f))
    return r


if __name__ == "__main__":
    for name, C in COINS.items():
        print("coin", name)
        for n in range(1, 13):
            st = state_evolve(C, n)[-1]
            ps = path_sum(C, n)
            same = {k: v for k, v in st.items() if v != Z} == {k: v for k, v in ps.items() if v != Z}
            books = sum(norm(a) for a in st.values()) == 25 ** n
            R = readings(C, n)
            sites = {}
            for (s, c), (k, amp, sq, least) in R.items():
                sites.setdefault(s, []).append((k, amp))
            dead = [s for s, v in sites.items() if all(a == Z for _, a in v)]
            interf = sum(1 for (k, amp, sq, l) in R.values() if norm(amp) != sq)
            print("  n %2d paths=state %s books %s reachable-but-zero sites %s interference slots %d of %d"
                  % (n, same, books, sorted(dead), interf, len(R)))
