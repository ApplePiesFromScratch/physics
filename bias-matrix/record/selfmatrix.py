"""selfmatrix: the bias vector matrix fed into itself.

The matrix's own rules and beliefs about itself become commitments: how strength starts, how clashes are snapped, what
a tie does, whether order matters, whether its verdicts depend on how things were counted or named, whether it can
judge everything including itself. Its contexts are its own runs: each kind of structure is a way the matrix could be,
and it fits when the matrix, run that way, reproduces what its runs actually showed.

Then the loop. The matrix judges its self-commitments, using the rules it currently holds. The survivors set its rules
for the next pass. When a pass changes nothing, the rules are at a fixed point.
"""
from itertools import permutations
from .bvm import Commitment as C, Kind, Context, Matrix, MODELS, contexts, census

one = lambda: iter([0])

SELF = [
    C("M_DEG", "self", "Strength starts where anchoring puts it", ["strength", "anchor", "start"]),
    C("M_LEVEL", "self", "Every commitment starts level", ["strength", "start", "equality"]),
    C("M_HIT", "self", "Resolve a context's clashes at once, by the cheapest set", ["clash", "snap", "context"]),
    C("M_GREEDY", "self", "Resolve clashes one at a time", ["clash", "snap", "patch"]),
    C("M_NEED", "self", "Every drop is needed to break a clash", ["snap", "clash", "necessity"]),
    C("M_ORDER", "self", "The order things arrive in never changes the verdict", ["order", "history", "verdict"]),
    C("M_NEUTRAL", "self", "The verdict does not depend on how the nouns were counted", ["encoding", "noun", "verdict"]),
    C("M_NAMEFREE", "self", "The verdict does not depend on what the commitments are called", ["name", "verdict", "encoding"]),
    C("M_FORCE", "self", "Every clash is resolved", ["clash", "verdict", "tie"]),
    C("M_THETA", "self", "知不知，上；不知知，病。(Daodejing 71: to know you do not know is highest; not knowing, yet "
      "taking yourself to know, is a sickness.) A tie is theta: named, not broken.", ["tie", "refusal", "verdict", "knowing"]),
    C("M_TOTAL", "self", "The matrix can give a verdict on every commitment, its own included", ["verdict", "self", "commitment"]),
]


def doubled(commits):
    """The same commitments, with every classical commitment's nouns counted twice (each noun and a copy)."""
    return [C(k.key, k.model, k.text, k.nouns + tuple(n + "'" for n in k.nouns)) if k.model == "classical" else k
            for k in commits]


FLIP = lambda s: "".join(chr(ord("Z") - (ord(ch) - ord("A"))) if "A" <= ch <= "Z" else ch for ch in s)


def renamed(commits):
    """The same commitments under names that sort the other way (Z for A), so any name-order tie-break flips."""
    return [C(FLIP(k.key), k.model, k.text, k.nouns) for k in commits], FLIP


def renamed_contexts(ctxs):
    """The same contexts, with every commitment key in every kind renamed the same way."""
    out = []
    for c in ctxs:
        kinds = []
        for k in c.kinds:
            nk = Kind(k.name, {FLIP(key): v for key, v in k.truths.items()}, k.structures, k.fits, k.mu)
            nk.count, nk.fitting = k.count, k.fitting
            kinds.append(nk)
        out.append(Context(c.key, c.name, c.observed, kinds))
    return out


_OBS = {}


def observations(ctxs=None):
    """Run the base matrix the ways the self-contexts ask about. Each entry is a count or a comparison read off
    complete censuses of all 5040 orders of the Part VI contexts."""
    if ctxs is None and "default" in _OBS:
        return _OBS["default"]
    remember = ctxs is None
    ctxs = ctxs or contexts()
    for c in ctxs:
        for k in c.kinds:
            k.decide()
    obs = {}
    for start in ("degree", "uniform"):
        surv = census("classical", ctxs, start=start)[0]
        obs["classical ends", start] = len(surv)
    joint = MODELS["joint"]
    for start in ("degree", "uniform"):
        base = _ends(joint, ctxs, start=start)
        twice = _ends(doubled(joint), ctxs, start=start)
        obs["neutral", start] = base == twice
    hit = _drops(joint, ctxs, snap="hitting")
    greedy = _drops(joint, ctxs, snap="greedy")
    obs["greedy extra"] = sorted(greedy - hit)
    cl = MODELS["classical"]
    first = _ends(cl, ctxs, start="uniform", ties="first")
    ren, flip = renamed(cl)
    rctxs = renamed_contexts(ctxs)
    last = _ends(ren, rctxs, start="uniform", ties="first")
    obs["force namefree"] = first == {tuple(sorted(flip(k) for k in s)) for s in last}
    theta_a = _ends(cl, ctxs, start="uniform")
    theta_b = _ends(ren, rctxs, start="uniform")
    obs["theta namefree"] = theta_a == {tuple(sorted(flip(k) for k in s)) for s in theta_b}
    if remember:
        _OBS["default"] = obs
    return obs


def _ends(commits, ctxs, **kw):
    out = set()
    for order in permutations(ctxs):
        out.add(tuple(sorted(Matrix(commits, **kw).run(order).alive)))
    return out


def _drops(commits, ctxs, **kw):
    out = set()
    for order in permutations(ctxs):
        M = Matrix(commits, **kw).run(order)
        out |= {k for e in M.log for k in e["snapped"]}
    return out


def self_contexts(obs):
    order = Context("s_order", "Does order matter?", "classical end states: %d from anchoring, %d level" % (
        obs["classical ends", "degree"], obs["classical ends", "uniform"]), [
        Kind("anchoring start, order-free", {"M_DEG": True, "M_LEVEL": False, "M_ORDER": True}, one,
             lambda s: obs["classical ends", "degree"] == 1),
        Kind("anchoring start, order matters", {"M_DEG": True, "M_LEVEL": False, "M_ORDER": False}, one, lambda s: True),
        Kind("level start, order-free", {"M_DEG": False, "M_LEVEL": True, "M_ORDER": True}, one,
             lambda s: obs["classical ends", "uniform"] == 1),
        Kind("level start, order matters", {"M_DEG": False, "M_LEVEL": True, "M_ORDER": False}, one, lambda s: True)])
    neutral = Context("s_neutral", "Does counting nouns twice change the verdict?", "unchanged: anchoring %s, level %s" % (
        obs["neutral", "degree"], obs["neutral", "uniform"]), [
        Kind("anchoring start, neutral", {"M_DEG": True, "M_LEVEL": False, "M_NEUTRAL": True}, one,
             lambda s: obs["neutral", "degree"]),
        Kind("anchoring start, not neutral", {"M_DEG": True, "M_LEVEL": False, "M_NEUTRAL": False}, one, lambda s: True),
        Kind("level start, neutral", {"M_DEG": False, "M_LEVEL": True, "M_NEUTRAL": True}, one,
             lambda s: obs["neutral", "uniform"]),
        Kind("level start, not neutral", {"M_DEG": False, "M_LEVEL": True, "M_NEUTRAL": False}, one, lambda s: True)])
    need = Context("s_need", "Is every drop needed?", "greedy drops beyond what is needed: %s" % obs["greedy extra"], [
        Kind("greedy, every drop needed", {"M_GREEDY": True, "M_HIT": False, "M_NEED": True}, one,
             lambda s: not obs["greedy extra"]),
        Kind("greedy, some drops spare", {"M_GREEDY": True, "M_HIT": False, "M_NEED": False}, one, lambda s: True),
        Kind("cheapest set, every drop needed", {"M_GREEDY": False, "M_HIT": True, "M_NEED": True}, one, lambda s: True),
        Kind("cheapest set, some drops spare", {"M_GREEDY": False, "M_HIT": True, "M_NEED": False}, one, lambda s: True)])
    ties = Context("s_ties", "Does a forced tie-break depend on names?", "forced: same under renaming %s; theta: %s" % (
        obs["force namefree"], obs["theta namefree"]), [
        Kind("force ties, names don't matter", {"M_FORCE": True, "M_THETA": False, "M_NAMEFREE": True}, one,
             lambda s: obs["force namefree"]),
        Kind("force ties, names matter", {"M_FORCE": True, "M_THETA": False, "M_NAMEFREE": False}, one, lambda s: True),
        Kind("ties are theta, names don't matter", {"M_FORCE": False, "M_THETA": True, "M_NAMEFREE": True}, one,
             lambda s: obs["theta namefree"]),
        Kind("ties are theta, names matter", {"M_FORCE": False, "M_THETA": True, "M_NAMEFREE": False}, one, lambda s: True)])
    selfref = Context("s_self", "A commitment about the matrix's own verdict", "D: 'the matrix snaps D'", [
        Kind("a verdict on everything", {"M_TOTAL": True}, lambda: iter(["snap", "keep"]), _diagonal),
        Kind("a verdict, or theta", {"M_TOTAL": False}, lambda: iter(["snap", "keep", "theta"]), _diagonal)])
    return [order, neutral, need, ties, selfref]


def _diagonal(verdict):
    """D says: 'the matrix snaps D'. The matrix snaps exactly the commitments that clash with what happens. Snap D and
    D came true, so it did not clash: wrong to snap. Keep D and D came false, so it clashed: wrong to keep. Only a
    named theta is consistent."""
    if verdict == "theta":
        return True
    d_true = verdict == "snap"
    clashes = not d_true
    return (verdict == "snap") == clashes


def judge(rules, sctx, commits=None, orders=None):
    """Run the matrix on its self-commitments with the given rules (start, snap, ties), over every order of the
    self-contexts. Returns the end states with counts."""
    from collections import Counter
    start, snap, ties = rules
    commits = commits or SELF
    ends = Counter()
    for order in (orders or permutations(sctx)):
        M = Matrix(commits, start=start, snap=snap, ties=ties).run(order)
        ends[tuple(sorted(M.alive))] += 1
    return ends


def next_rules(rules, ends):
    """The survivors set the next rules. A setting changes only if every order agrees; otherwise it is theta and
    the old setting stays."""
    start, snap, ties = rules
    states = [set(s) for s in ends]
    def decide(a, b, va, vb, old):
        sides = {(a in s, b in s) for s in states}
        if sides == {(True, False)}:
            return va
        if sides == {(False, True)}:
            return vb
        return old
    return (decide("M_DEG", "M_LEVEL", "degree", "uniform", start),
            decide("M_HIT", "M_GREEDY", "hitting", "greedy", snap),
            decide("M_THETA", "M_FORCE", "theta", "first", ties))


def evolve(rules, sctx, passes=8):
    """Feed the matrix into itself until its rules stop changing. Returns the path of rules and end states."""
    path = []
    for _ in range(passes):
        ends = judge(rules, sctx)
        path.append((rules, ends))
        new = next_rules(rules, ends)
        if new == rules:
            break
        rules = new
    return path
