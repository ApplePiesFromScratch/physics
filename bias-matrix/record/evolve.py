"""evolve: the bias vector matrix, de-reified a step further, and turned on its author's readings of it.

Three changes, each taken from James's pattern:
  drag         complexity carries load. Each anchor costs coherence every round (Matrix(drag=...)), so anchoring is
               no longer the same as strength.
  emergence    an alphabet is not handed to an operation. It is what the operation holds stable from a seed: V is a
               fixed point, and where no fixed point forms within the cut, the reading is theta.
  the door     the matrix is a map, not a judge. A sentence about its own output is not written in its alphabet, so it
               is refused at the door. The start is part of the rule (G), not an output; each start is its own map.

Then the readings I wrote about the matrix go in as commitments, each read at the cut it was made at (A) and at one
second cut chosen before running (B). A reading survives only if it holds at both.
"""
from fractions import Fraction
from itertools import permutations
from collections import Counter
from .bvm import Commitment as C, Kind, Context, Matrix, MODELS, contexts, census
from . import selfmatrix as S

one = lambda: iter([0])


# ── emergence: an alphabet as what an operation holds stable ───────────────────────────────────────────────────────
OPS = {
    "product": lambda a, b: a * b,
    "min": lambda a, b: min(a, b),
    "max": lambda a, b: max(a, b),
    "lukasiewicz": lambda a, b: max(Fraction(0), a + b - 1),
    "average": lambda a, b: (a + b) / 2,
}


def generate(op, seed, rounds=10):
    """Close a seed under an operation, one round at a time. Returns (the round it stopped growing, or None if it was
    still growing at the cut, and the size after each round)."""
    V = set(seed)
    sizes = [len(V)]
    for r in range(rounds):
        new = {op(a, b) for a in V for b in V} - V
        if not new:
            return r, sizes
        V |= new
        sizes.append(len(V))
    return None, sizes


# ── the door: the map, its start in G ──────────────────────────────────────────────────────────────────────────────
MAP = C("M_MAP", "self", "Every commitment written in its alphabet gets an output in its alphabet, or theta; a sentence "
        "not written in it is refused at the door", ["output", "alphabet", "door"])
SELF_G = [k for k in S.SELF if k.key not in ("M_DEG", "M_LEVEL")] + [MAP]


def door_context():
    """D: 'the map snaps D'. Admitted as a letter, only theta is consistent (Unit 28). Refused at the door, nothing
    is claimed, so nothing clashes."""
    return Context("s_door", "D at the door", "D names the map's own output", [
        Kind("D admitted, output snap or keep", {"M_TOTAL": True, "M_MAP": False}, lambda: iter(["snap", "keep"]), S._diagonal),
        Kind("D admitted, output theta", {"M_TOTAL": False, "M_MAP": False}, lambda: iter(["theta"]), S._diagonal),
        Kind("D refused at the door", {"M_TOTAL": False, "M_MAP": True}, one, lambda s: True)])


def contexts_for(start, obs):
    """The self-contexts for one map: its start is fixed, so only what that map's runs showed counts."""
    order = Context("s_order", "Does order matter, for this map?", "end states: %d" % obs["classical ends", start], [
        Kind("order-free", {"M_ORDER": True}, one, lambda s: obs["classical ends", start] == 1),
        Kind("order matters", {"M_ORDER": False}, one, lambda s: True)])
    neutral = Context("s_neutral", "Does counting nouns twice change this map's output?", "unchanged: %s" % obs["neutral", start], [
        Kind("neutral", {"M_NEUTRAL": True}, one, lambda s: obs["neutral", start]),
        Kind("not neutral", {"M_NEUTRAL": False}, one, lambda s: True)])
    rest = [c for c in S.self_contexts(obs) if c.key in ("s_need", "s_ties")]
    return [order, neutral] + rest + [door_context()]


def evolve_map(start, obs, rules=("hitting", "first"), passes=8, drag=0):
    """The loop for one map: its start held fixed as part of G, snapping and ties set by what survives."""
    ctxs = contexts_for(start, obs)
    path = []
    for _ in range(passes):
        snap, ties = rules
        ends = Counter()
        for order in permutations(ctxs):
            M = Matrix(SELF_G, start=start, snap=snap, ties=ties, drag=drag).run(order)
            ends[tuple(sorted(M.alive))] += 1
        path.append((rules, ends))
        _, new_snap, new_ties = S.next_rules((start,) + rules, ends)
        if (new_snap, new_ties) == rules:
            break
        rules = (new_snap, new_ties)
    return path


def triple(start, path, obs):
    """Read (V, G, theta) off a map's fixed point: what held in every order, the rules, and where no dominant vector
    formed."""
    rules, ends = path[-1]
    V = sorted(set.intersection(*(set(s) for s in ends)))
    unsettled = sorted(set.union(*(set(s) for s in ends)) - set(V))
    ctxs = contexts_for(start, obs)
    M = Matrix(SELF_G, start=start, snap=rules[0], ties=rules[1]).run(ctxs)
    theta = sorted({e["context"] for e in M.log if e["theta"]}) + unsettled
    return V, (start,) + rules, theta


# ── my readings, as commitments ────────────────────────────────────────────────────────────────────────────────────
R = lambda key, text, nouns: C(key, "reading", text, nouns)
READINGS = [
    R("I1", "Every joint core holds a classical commitment", ["core", "classical", "every"]),
    R("I1Q", "Every joint core holds a classical commitment, when a stamped door counts as paid", ["core", "classical", "door", "cut"]),
    R("I2", "Order changes the classical model's end state, from a level start", ["order", "end", "start"]),
    R("I3", "Dropping a commitment raises every commitment that shares its nouns", ["noun", "drop", "share"]),
    R("I4", "The top failing noun across the five domains is property or value", ["noun", "property", "value"]),
    R("I4Q", "The top failing noun is a word the encoder put into more than one fixed commitment", ["noun", "encoder", "word"]),
    R("I6", "The matrix cannot choose its own start", ["matrix", "start", "choice"]),
    R("I6Q", "Each start is its own map, and each reaches its own fixed point", ["start", "map", "fixed"]),
    R("I7", "A naive self-belief returns only when its context is removed", ["belief", "context", "removal"]),
    R("I9", "A forced tie-break lets names decide the output", ["tie", "name", "output"]),
    R("I9Q", "Where a tie is forced, names can decide the output; where nothing ties, they cannot", ["tie", "name", "output", "cut"]),
    R("I10", "Strain spreads through nouns: identity drops at the ship more often after a time context", ["strain", "noun", "identity"]),
    R("I11", "The relational model never clashes", ["relational", "clash", "never"]),
    R("I11Q", "The relational model clashes only through a stamped door", ["relational", "clash", "door"]),
    R("I13", "Strength follows anchoring", ["strength", "anchor"]),
    R("I13Q", "Strength is what flowed in, minus what drag and clashes took", ["strength", "flow", "drag"]),
]
DRAG_B = 2                                  # cut B's drag: 2 per anchor per round


def _ends_count(model, ctxs, **kw):
    return len(census(model, ctxs, **kw)[0])


def _gainers(drop, rounds=40, drag=0):
    M = Matrix(MODELS["classical"], drag=drag)
    before = {k: M.strength(k) for k in M.c}
    M.P.leave("coh", drop, M.strength(drop), "snapped")
    M.alive.discard(drop)
    for _ in range(rounds):
        M.spread()
    sharers = {k for k in M.alive if set(M.c[k].nouns) & set(M.c[drop].nouns)}
    return sharers, {k for k in M.alive if M.strength(k) > before[k]}


def _spread_rates(ctxs, drag=0):
    t = Counter()
    for order in permutations(ctxs):
        M = Matrix(MODELS["classical"], drag=drag).run(order)
        pos = {e["context"]: i for i, e in enumerate(M.log)}
        first = pos["twins"] < pos["theseus"] or pos["simultaneity"] < pos["theseus"]
        t[(any("I" in e["snapped"] for e in M.log), first)] += 1
    after = Fraction(t[(True, True)], t[(True, True)] + t[(False, True)])
    before = Fraction(t[(True, False)], t[(True, False)] + t[(False, False)])
    return after, before


def _top_failing(auto):
    from .domains import DOMAINS, blocks, auto_nouns
    dom = {k.key: k for v in DOMAINS.values() for k in v}
    use = {k: (C(k, v.model, v.text, auto_nouns(v)) if auto else v) for k, v in dom.items()}
    ctxs = [c for name, cs in blocks().items() if name != "dao" for c in cs]
    load = Counter(n for c in ctxs for core in c.cores(use) for k in core for n in use[k].nouns)
    top = load.most_common(1)[0][0]
    fixed_uses = sum(top in use[k].nouns for k in use if use[k].model == "classical")
    return top, fixed_uses


def _monotone(drag, rounds=200):
    M = Matrix(MODELS["classical"], start="uniform", drag=drag)
    for _ in range(rounds):
        M.spread(); M.pay_drag()
    pairs = [(len(M.c[a].nouns), M.strength(a), len(M.c[b].nouns), M.strength(b)) for a in M.c for b in M.c]
    return all((na < nb) <= (sa <= sb) for na, sa, nb, sb in pairs), M.P.books()


def _names_decide(model, ctxs):
    ren, flip = S.renamed(MODELS[model])
    a = S._ends(MODELS[model], ctxs, start="uniform", ties="first")
    b = S._ends(ren, S.renamed_contexts(ctxs), start="uniform", ties="first")
    ties = sum(bool(e["theta"]) for o in permutations(ctxs) for e in Matrix(MODELS[model], start="uniform").run(o).log)
    return a != {tuple(sorted(flip(k) for k in s)) for s in b}, ties


def _returns_only_by_removal(obs, drag=0):
    ctxs = contexts_for("degree", obs)
    def kept(cs):
        ends = Counter()
        for order in permutations(cs):
            ends[tuple(sorted(Matrix(SELF_G, start="degree", snap="hitting", ties="theta", drag=drag).run(order).alive))] += 1
        return set.intersection(*(set(s) for s in ends))
    full = kept(ctxs)
    naive = {"M_TOTAL", "M_ORDER", "M_NEUTRAL"}
    each = all(kept([c for c in ctxs if c.key != drop]) - full == {k}
               for drop, k in (("s_door", "M_TOTAL"), ("s_order", "M_ORDER"), ("s_neutral", "M_NEUTRAL")))
    return each and not (full & naive)


def _start_theta(obs, drag=0):
    """In the old self-loop (start as a commitment), do both starts survive in every order?"""
    ends = set()
    for order in permutations(S.self_contexts(obs)):
        ends.add(tuple(sorted(Matrix(S.SELF, start="degree", snap="hitting", ties="theta", drag=drag).run(order).alive)))
    return all({"M_DEG", "M_LEVEL"} <= set(e) for e in ends)


def read_at(cut, obs, ctxs=None):
    """Every reading's truth at one cut. A: the cut the reading was made at. B: the second cut fixed beforehand."""
    ctxs = ctxs or contexts()
    for c in ctxs:
        for k in c.kinds:
            k.decide()
    B = cut == "B"
    drag = DRAG_B if B else 0
    joint = [k.key for k in MODELS["joint"]]
    rel = [k.key for k in MODELS["relational"]]
    jcores = [core for c in ctxs for core in c.cores(joint, strict=B)]
    jcores_paid = [core for c in ctxs for core in c.cores(joint)]
    classical = {k.key for k in MODELS["joint"] if k.model == "classical"}
    rcores = [core for c in ctxs for core in c.cores(rel, strict=B)]
    mu_only = {k for c in ctxs for k in c.mu_only(rel)}
    sharers, gainers = _gainers("G" if B else "R", drag=0)
    after, before = _spread_rates(ctxs, drag=drag)
    top, fixed_uses = _top_failing(auto=B)
    mono, books = _monotone(drag)
    names, ties = _names_decide("joint" if B else "classical", ctxs)
    paths = {s: evolve_map(s, obs, drag=drag) for s in ("degree", "uniform")}
    old_theta = _start_theta(obs, drag)
    T = {
        "I1": all(set(core) & classical for core in jcores),
        "I1Q": all(set(core) & classical for core in jcores_paid),
        "I2": len({tuple(sorted(Matrix(MODELS["classical"], start="uniform", drag=drag).run(o).alive))
                   for o in permutations(ctxs)}) > 1,
        "I3": sharers <= gainers,
        "I4": top in ("property", "value"),
        "I4Q": fixed_uses > 1,
        "I6": old_theta,
        "I6Q": all(len(p) < 8 for p in paths.values()),
        "I7": _returns_only_by_removal(obs, drag=drag),
        "I9": names,
        "I9Q": names if ties else not names,
        "I10": after > before,
        "I11": not rcores,
        "I11Q": all(len(core) == 1 and core[0] in mu_only for core in rcores),
        "I13": mono,
        "I13Q": books,
    }
    return T, {"rates": (after, before), "top": top, "ties": ties, "rcores": rcores}


def cut_contexts(obs):
    TA, _ = read_at("A", obs)
    TB, _ = read_at("B", obs)
    return [Context("cut_A", "The cut each reading was made at", "as built", [Kind("the runs", TA, one, lambda s: True)]),
            Context("cut_B", "A second cut", "strict stamped doors, drag 2, mechanical nouns, another drop, the joint "
                    "model", [Kind("the runs", TB, one, lambda s: True)])], TA, TB


UNIVERSAL = {"every", "never", "only", "all", "always", "cannot"}


def quantifiers(keys):
    """How many universal words the readings' own glosses use, per reading."""
    texts = {k.key: k.text.lower().replace(",", " ").replace(";", " ").replace(":", " ").split() for k in READINGS}
    return {k: sum(w in UNIVERSAL for w in texts[k]) for k in keys}
