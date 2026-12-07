"""bvm: the bias vector matrix, in propagation-logic terms.

James Pugmire's bias vector matrix: every commitment a model makes is a biased vector (a G that writes toward an outcome),
anchored to nouns. A noun's strength is how many commitments anchor it, and a commitment's strength is what it draws
back from the nouns it anchors: the matrix reads itself (recursive patterning). Here:

  places        commitments and nouns, each holding whole-number coherence ("coh")
  transfers     each round, every node passes half its coherence along its anchors, in equal shares, with any remainder
                held where it is (the lazy walk); the books close by construction
  doors         "held"     coherence the world feeds a commitment that met a context and survived it
                "strained" a share lost by every commitment caught in a clash it survived
                "mu"       a share lost by a commitment that survives only by adding a stamped letter (a patch)
                "snapped"  everything a commitment held when a clash dropped it
  a clash       a core: a set of commitments that no structure of the context satisfies together, while every smaller
                set is satisfied (decided by complete enumeration of the context's structures)
  the snap      in a core, the commitment holding the least coherence is dropped: the dominant vectors survive and look
                like "the" answer. If the least is shared, there is no dominant vector: theta, nothing dropped
  readings      survivors, what was snapped, strengths, and where the clashes sit, each read at a stated cut

The encoding (which commitments, which nouns, which structures) is a stated choice, sealed in the ledger before any run.
"""
from fractions import Fraction
from itertools import product, combinations
from .core import Places, THETA
from .carry import Carry
from .mech import Line


# ── commitments: (key, model, text, nouns) ─────────────────────────────────────────────────────────────────────────
class Commitment:
    def __init__(self, key, model, text, nouns):
        self.key, self.model, self.text, self.nouns = key, model, text, tuple(nouns)

    def __repr__(self):
        return self.key


C = Commitment
CLASSICAL = [
    C("R", "classical", "Realism: properties have values before and apart from any measurement",
      ["property", "value", "object", "measurement"]),
    C("NC", "classical", "Noncontextuality: a value does not depend on what else is measured with it",
      ["property", "value", "context"]),
    C("G", "classical", "Global now: any two events have one true order", ["time", "now", "event", "order"]),
    C("T", "classical", "One elapsed time: between two meetings, one duration elapsed", ["time", "duration", "clock", "event"]),
    C("I", "classical", "Intrinsic identity: exactly one later object is the original", ["object", "identity", "time"]),
    C("M", "classical", "Material criterion: the original is whichever kept the original parts", ["object", "part", "identity"]),
    C("FM", "classical", "Form criterion: the original is whichever continued the form", ["object", "form", "identity"]),
    C("E", "classical", "Global energy conservation: the universe's energy never changes", ["energy", "quantity", "universe"]),
    C("K", "classical", "Momentum is conserved in a collision", ["momentum", "object", "collision"]),
]
SHARED = [
    C("L", "both", "Locality: an outcome here does not depend on a setting chosen there", ["outcome", "setting", "space", "signal"]),
    C("F", "both", "Free choice: settings are not correlated with what is measured", ["setting", "observer", "choice"]),
    C("P", "both", "Relativity principle: no inertial frame is preferred", ["frame", "law", "motion"]),
]
RELATIONAL = [
    C("RV", "relational", "Values are readings at a cut: no value before the interaction that reads it",
      ["value", "reading", "cut", "relation", "measurement"]),
    C("RO", "relational", "Order is relational: invariant only where a causal relation links the events",
      ["order", "event", "relation", "cause", "frame"]),
    C("TL", "relational", "Elapsed time is latches accumulated along a path", ["time", "latch", "path", "history", "clock"]),
    C("RI", "relational", "Identity is a reading by a stated relation", ["identity", "reading", "relation", "object"]),
    C("B", "relational", "Books close: every change is a transfer or a counted door",
      ["quantity", "door", "transfer", "place", "energy", "momentum"]),
]
MODELS = {"classical": CLASSICAL + SHARED, "relational": RELATIONAL + SHARED, "joint": CLASSICAL + SHARED + RELATIONAL}


# ── contexts: structures, each with the truth of every commitment it bears on, and whether it fits what was observed ─
class Kind:
    """One kind of structure a context could have. truths: commitment key -> True/False in every structure of this kind.
    structures(): every structure of the kind (enumerated completely). fits(s): does s reproduce what was observed?
    mu: True if this kind exists only by adding a stamped letter (a patch)."""
    def __init__(self, name, truths, structures, fits, mu=False):
        self.name, self.truths, self.structures, self.fits, self.mu = name, truths, structures, fits, mu
        self.count = self.fitting = None

    def decide(self):
        """Complete enumeration: how many structures of this kind exist, and how many fit the observation."""
        if self.count is None:
            self.count = self.fitting = 0
            for s in self.structures():
                self.count += 1
                self.fitting += bool(self.fits(s))
        return self.fitting > 0


class Context:
    def __init__(self, key, name, observed, kinds):
        self.key, self.name, self.observed, self.kinds = key, name, observed, kinds
        self.keys = set().union(*(k.truths for k in kinds))

    def satisfiable(self, active, allow_mu=True):
        return any(k.decide() and (allow_mu or not k.mu) and all(k.truths.get(c, True) for c in active)
                   for k in self.kinds)

    def cores(self, keys, strict=False):
        """Every minimal set of the given commitments (those this context bears on) that no fitting structure satisfies.
        strict: a kind that exists only by a stamped letter does not count as fitting."""
        rel = sorted(set(keys) & self.keys)
        memo = self.__dict__.setdefault("_memo", {})
        if (tuple(rel), strict) in memo:
            return memo[(tuple(rel), strict)]
        sat = lambda S: self.satisfiable(S, allow_mu=not strict)
        found = []
        for size in range(1, len(rel) + 1):
            for S in combinations(rel, size):
                if any(set(f) <= set(S) for f in found):
                    continue
                if not sat(S) and all(sat(set(S) - {x}) for x in S):
                    found.append(S)
        memo[(tuple(rel), strict)] = found
        return found

    def mu_only(self, keys):
        """Commitments that survive here only through a kind that adds a stamped letter."""
        return sorted(c for c in set(keys) & self.keys
                      if self.satisfiable([c]) and not self.satisfiable([c], allow_mu=False))


def _bell():
    sg = {(0, 0): 1, (0, 1): 1, (1, 0): 1, (1, 1): -1}
    pm = (1, -1)
    def local():                                   # one table of pre-existing values A0 A1 B0 B1, used for every pair
        for A0, A1, B0, B1 in product(pm, repeat=4):
            A, B = (A0, A1), (B0, B1)
            yield sum(sg[x, y] * A[x] * B[y] for x, y in sg)
    def setting_dependent():                       # the table is chosen knowing which pair will be set: no free choice
        tables = list(product(pm, repeat=4))
        for lam in product(range(16), repeat=4):
            s = 0
            for (x, y), l in zip(sorted(sg), lam):
                A0, A1, B0, B1 = tables[l]
                s += sg[x, y] * (A0, A1)[x] * (B0, B1)[y]
            yield s
    def nonlocal_():                               # Alice's value may depend on Bob's setting
        for t in product(pm, repeat=8):
            yield sum(sg[x, y] * t[2 * (2 * x + y)] * t[2 * (2 * x + y) + 1] for x, y in sg)
    def readings():                                # no values before the run; each pair's correlation is its own reading
        for E in product((-1, 0, 1), repeat=4):
            yield sum(sg[p] * e for p, e in zip(sorted(sg), E))
    fits = lambda S: S > 2                         # measured: CHSH S above 2 (loophole-free tests, 2015 on)
    return Context("bell", "Bell (CHSH)", "CHSH S > 2", [
        Kind("local values", {"R": True, "L": True, "F": True, "RV": False}, local, fits),
        Kind("values chosen knowing the settings", {"R": True, "L": True, "F": False, "RV": False}, setting_dependent, fits),
        Kind("nonlocal values", {"R": True, "L": False, "F": True, "RV": False}, nonlocal_, fits),
        Kind("readings only", {"R": False, "L": True, "F": True, "RV": True}, readings, fits)])


def _pm():
    # Peres-Mermin square: rows multiply to +1; columns to +1, +1, -1 (operator identities, measured in each context)
    rows = [[(r, c) for c in range(3)] for r in range(3)]
    cols = [[(r, c) for r in range(3)] for c in range(3)]
    want = [1, 1, 1, 1, 1, -1]
    ctxs = rows + cols
    def one_value_each():
        for v in product((1, -1), repeat=9):
            yield {(r, c): v[3 * r + c] for r in range(3) for c in range(3)}
    def fits_free(val):
        return all(val[a] * val[b] * val[c] == w for (a, b, c), w in zip(ctxs, want))
    def per_context():
        triples = [t for t in product((1, -1), repeat=3)]
        for choice in product(triples, repeat=6):
            yield choice
    def fits_ctx(choice):
        return all(t[0] * t[1] * t[2] == w for t, w in zip(choice, want))
    return Context("pm", "Peres-Mermin square", "each context's product as measured", [
        Kind("one value per property", {"R": True, "NC": True, "RV": False}, one_value_each, fits_free),
        Kind("values that depend on the context", {"R": True, "NC": False, "RV": False}, per_context, fits_ctx),
        Kind("readings only", {"R": False, "NC": True, "RV": True}, per_context, fits_ctx)])


FRAMES = [Fraction(k, 10) for k in range(-9, 10)]
EVENTS = {"a": (0, 0), "b": (1, 3), "c": (5, 3)}         # (t, x), c = 1: a-b spacelike, a-c timelike


def order(v, e1, e2):
    (t1, x1), (t2, x2) = EVENTS[e1], EVENTS[e2]
    d = (t2 - t1) - v * (x2 - x1)                         # sign of t' difference; the Lorentz factor is positive
    return (d > 0) - (d < 0)


def _simultaneity():
    pairs = [("a", "b"), ("a", "c")]
    timelike = lambda e1, e2: abs(EVENTS[e2][0] - EVENTS[e1][0]) > abs(EVENTS[e2][1] - EVENTS[e1][1])
    signs = {p: {order(v, *p) for v in FRAMES} for p in pairs}
    one = lambda: iter([0])
    return Context("simultaneity", "Simultaneity", "orders seen from 19 frames, v = -9/10 to 9/10", [
        Kind("a preferred frame", {"G": True, "P": False, "RO": False}, one, lambda s: True),
        Kind("one order, every frame equal", {"G": True, "P": True, "RO": False}, one,
             lambda s: all(len(signs[p]) == 1 for p in pairs)),
        Kind("order relative to frame", {"G": False, "P": True, "RO": True}, one,
             lambda s: all(len(signs[p]) == 1 for p in pairs if timelike(*p)))])


def clocks():
    """Twins: home stays put 10 units; the traveller goes out 5 at v = 3/5 and back 5. Proper time per leg is
    sqrt(25 - 9) = 4. Returns (home, traveller) by the Minkowski interval, and by latches counted along each path."""
    leg = 5 * 5 - 3 * 3
    root = next(r for r in range(leg + 1) if r * r == leg)
    interval = (10, 2 * root)
    home, away = Carry(1, 1), Carry(4, 5)                  # ticks per frame latch along each path
    latched = (sum(home.tick() for _ in range(10)), sum(away.tick() for _ in range(10)))
    return interval, latched


def _twins():
    interval, latched = clocks()
    one = lambda: iter([0])
    return Context("twins", "Twins", "clocks read %d and %d at the meeting" % interval, [
        Kind("one duration", {"T": True, "TL": False}, one, lambda s: interval[0] == interval[1]),
        Kind("latches per path", {"T": False, "TL": True}, one, lambda s: latched == interval)])


def ship():
    """Theseus: 10 planks, one replaced per latch, old planks kept. Returns (original planks in A, in B)."""
    A = list(range(10)); pile = []
    for i in range(10):
        pile.append(A[i]); A[i] = 100 + i
    return sum(p < 100 for p in A), sum(p < 100 for p in pile)


def _theseus():
    in_A, in_B = ship()
    mpick = "A" if in_A > in_B else "B"                    # the material criterion's pick, read from the planks
    fpick = "A"                                            # A was never taken apart: the form continued there
    kinds = []
    for D in [(), ("A",), ("B",), ("A", "B")]:
        kinds.append(Kind("designate %s" % ("+".join(D) or "none"),
                          {"I": len(D) == 1, "M": mpick in D, "FM": fpick in D, "RI": False},
                          lambda: iter([0]), lambda s: True))
    kinds.append(Kind("readings by relation", {"I": False, "M": True, "FM": True, "RI": True}, lambda: iter([0]), lambda s: True))
    return Context("theseus", "Ship of Theseus", "A keeps %d original planks, B keeps %d" % (in_A, in_B), kinds)


def _billiards():
    L = Line(); L.body("a", 0, 1, p=6); L.body("b", 1, 5, p=0)
    p0, k0 = L.p("a") + L.p("b"), L.kinetic2()
    L.collide("a", "b")
    truths = {"K": L.p("a") + L.p("b") == p0, "E": L.kinetic2() == k0, "B": L.P.books()}
    return Context("billiards", "A collision", "momentum %s, energy %s" % (p0, k0),
                   [Kind("the run", truths, lambda: iter([0]), lambda s: True)])


def _expansion():
    a1, a2, e1 = 1, 2, 10
    e2 = Fraction(e1 * a1, a2)                             # a photon's energy goes as 1/(scale factor): cosmological redshift
    one = lambda: iter([0])
    return Context("expansion", "An expanding universe", "a photon's energy %s -> %s as the scale doubles" % (e1, e2), [
        Kind("no door, nothing lost", {"E": True, "B": True}, one, lambda s: e2 == e1),
        Kind("a door named 'expansion'", {"E": False, "B": True}, one, lambda s: True, mu=True),
        Kind("no global books", {"E": False, "B": False}, one, lambda s: True)])


def contexts():
    return [_bell(), _pm(), _simultaneity(), _twins(), _theseus(), _billiards(), _expansion()]


# ── the matrix: coherence in places, passed along anchors, drained by clashes ──────────────────────────────────────
class Matrix:
    HELD, SHARE_STRAIN, ROUNDS = 30, 8, 4

    def __init__(self, commits, start="degree", unit=60, snap="hitting", head=None, ties="theta", drag=0):
        self.snap, self.ties, self.drag = snap, ties, drag
        self.c = {k.key: k for k in commits}
        self.alive = set(self.c)
        self.P = Places(["coh"])
        nouns = {}
        for k in commits:
            for n in k.nouns:
                nouns[n] = nouns.get(n, 0) + 1
        self.nouns = nouns
        for k in commits:
            n = unit * (len(k.nouns) if start == "degree" else 4)
            if head and k.model in head:
                n = n * head[k.model]                      # a head start for one model: a stated bias, swept in Unit 25
            self.P.put("coh", k.key, n)
        for n, d in nouns.items():
            self.P.put("coh", "n:" + n, unit * d if start == "degree" else unit * 4)
        self.log = []

    def edges(self):
        return [(k, "n:" + n) for k in sorted(self.alive) for n in self.c[k].nouns]

    def spread(self):
        """One lazy round: every node passes half its coherence along its live anchors, in equal whole shares."""
        key = frozenset(self.alive)
        if getattr(self, "_nbr_key", None) != key:
            nbr = {}
            for a, b in self.edges():
                nbr.setdefault(a, []).append(b); nbr.setdefault(b, []).append(a)
            self._nbr, self._nbr_key = nbr, key
        nbr = self._nbr
        sends = []
        for node, ns in nbr.items():
            share = self.P.held("coh", node) // 2 // len(ns)
            sends += [(node, m, share) for m in ns]
        for a, b, n in sends:                              # read the round as found, then hand on
            self.P.move("coh", a, b, n)

    def strength(self, key):
        return self.P.held("coh", key)

    def latch(self, ctx):
        """Meet one context: find its clashes among live commitments, snap or strain, feed survivors, spread."""
        entry = {"context": ctx.key, "cores": [], "snapped": [], "theta": [], "mu": []}
        if self.snap == "hitting":
            return self._latch_hitting(ctx, entry)
        for core in ctx.cores(self.alive):
            live = [k for k in core if k in self.alive]
            if len(live) < len(core):
                continue                                   # already broken by an earlier snap this latch
            least = min(self.strength(k) for k in live)
            weakest = [k for k in live if self.strength(k) == least]
            entry["cores"].append(tuple(core))
            if len(weakest) == 1:
                k = weakest[0]
                self.P.leave("coh", k, self.strength(k), "snapped")
                self.alive.discard(k)
                entry["snapped"].append(k)
            else:
                entry["theta"].append(tuple(core))
            for k in live:
                if k in self.alive:
                    self.P.leave("coh", k, self.strength(k) // self.SHARE_STRAIN, "strained")
        clashed = {k for core in entry["cores"] for k in core}
        for k in ctx.mu_only(self.alive):
            self.P.leave("coh", k, self.strength(k) // self.SHARE_STRAIN, "mu")
            entry["mu"].append(k)
        for k in sorted((self.alive & ctx.keys) - clashed - set(entry["mu"])):
            self.P.enter("coh", k, self.HELD, "held")
        for _ in range(self.ROUNDS):
            self.spread()
        entry["books"] = self.P.books()
        self.log.append(entry)
        return entry

    def _latch_hitting(self, ctx, entry):
        """Drop the cheapest minimal set of commitments that breaks every clash of this context at once."""
        cores = ctx.cores(self.alive)
        entry["cores"] = [tuple(c) for c in cores]
        if cores:
            pool = sorted(set().union(*cores))
            hits = []
            for size in range(1, len(pool) + 1):
                for H in combinations(pool, size):
                    if all(set(c) & set(H) for c in cores) and not any(set(h) <= set(H) for h in hits):
                        hits.append(H)
            cost = {H: sum(self.strength(k) for k in H) for H in hits}
            least = min(cost.values())
            cheapest = [H for H in hits if cost[H] == least]
            if len(cheapest) > 1 and self.ties in ("first", "last"):
                cheapest = [sorted(cheapest)[0 if self.ties == "first" else -1]]   # a forced break: by name order
            agreed = set.intersection(*(set(H) for H in cheapest))   # what every cheapest fix drops: a dominant vector
            for k in sorted(agreed):
                self.P.leave("coh", k, self.strength(k), "snapped")
                self.alive.discard(k)
                entry["snapped"].append(k)
            if len(cheapest) > 1:
                entry["theta"] = [tuple(c) for c in cores if not set(c) & agreed]
            for k in pool:
                if k in self.alive:
                    self.P.leave("coh", k, self.strength(k) // self.SHARE_STRAIN, "strained")
        return self._finish(ctx, entry)

    def _finish(self, ctx, entry):
        clashed = {k for core in entry["cores"] for k in core}
        for k in ctx.mu_only(self.alive):
            self.P.leave("coh", k, self.strength(k) // self.SHARE_STRAIN, "mu")
            entry["mu"].append(k)
        for k in sorted((self.alive & ctx.keys) - clashed - set(entry["mu"])):
            self.P.enter("coh", k, self.HELD, "held")
        for _ in range(self.ROUNDS):
            self.spread()
            self.pay_drag()
        entry["books"] = self.P.books()
        self.log.append(entry)
        return entry

    def pay_drag(self):
        """Relational drag: each live commitment pays `drag` per anchor per round, out through the door "drag".
        A commitment that anchors more nouns carries more load, so the simpler propagates further."""
        if not self.drag:
            return
        for k in sorted(self.alive):
            cost = min(self.strength(k), self.drag * len(self.c[k].nouns))
            if cost:
                self.P.leave("coh", k, cost, "drag")

    def run(self, ctxs):
        for ctx in ctxs:
            self.latch(ctx)
        return self


# ── closure: the same operation under a new alphabet ───────────────────────────────────────────────────────────────
def census(model, ctxs, start="degree", snap="hitting", head=None):
    """Run the matrix once for every order of the contexts. Returns (survivor sets with counts, snaps with counts,
    theta counts by context, books closed on every latch of every run, the runs' logs)."""
    from itertools import permutations
    from collections import Counter
    surv, snaps, theta, books, logs = Counter(), Counter(), Counter(), True, []
    for order in permutations(ctxs):
        M = Matrix(MODELS[model], start=start, snap=snap, head=head).run(order)
        books &= all(e["books"] for e in M.log)
        surv[tuple(sorted(M.alive))] += 1
        for e in M.log:
            snaps.update(e["snapped"])
            if e["theta"]:
                theta[e["context"]] += 1
        logs.append([e["context"] for e in M.log] and M.log)
    return surv, snaps, theta, books, logs


def alphabet(n):
    return [Fraction(i, n - 1) for i in range(n)]


def closure(op, V):
    """Every output op writes on V x V, and which of them leave V (leaks)."""
    leaks = sorted({op(a, b) for a in V for b in V} - set(V))
    return leaks


def leftover(op1, op2, V):
    """Pairs where two G that share a name write different letters."""
    return [(a, b, op1(a, b), op2(a, b)) for a in V for b in V if op1(a, b) != op2(a, b)]


def snap(x, V):
    """Round a leaked output back to the nearest letter. A tie between letters is theta: no dominant vector."""
    best = min(abs(x - v) for v in V)
    near = [v for v in V if abs(x - v) == best]
    return near[0] if len(near) == 1 else THETA
