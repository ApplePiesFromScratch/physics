"""plm: the bias matrix run on James Pugmire's Propagation Logic kernel (pl/PROCESS.py, copied unchanged).

Knobs, named (guardrail 1):
  V      Q (int or Fraction) for every load, speed and price; the commitments' truth letters per enumerated structure
  G      carry a pattern through a context (a STEP), guard it (GUARD), reconfigure it (RECONFIG) with a registered
         migration that names its cut (MIGRATE); route choice by the load rules: AND = + along, OR = min across
  theta  a tie in a clash (no member's load exceeds the others): nothing reconfigures, the clash is named;
         the meta ledger's budget: past it the run is Decohered (state may exist; result is not legal)

The mechanism is useful_pattern.py's, in exact fractions:
  a commitment is a pattern with loaded history L, depositing eta per unit of propagation (L += eta * v);
  speed v = C / (C + L + drag), drag = the loads of the other patterns carried through the same context;
  in a clash (a set no structure of the context carries together) the member with the largest own load
  reconfigures: it keeps kappa * L as a narrower core (its cut named: this context leaves its scope) and vents
  (1 - kappa) * L as n simple children, readings at this context. Load is conserved; nothing is erased;
  a pattern whose load passes theta_local vents the same way without a clash.

Stipulated, as PROCESS.py says of its prices: kappa = 2/5 and n = 3 (from useful_pattern.py), eta, theta_local, the
support C of a context, and each commitment's starting load (two cuts are run for the last).
No price is attached to any commitment for being of one model or another: only operations pay.
"""
from fractions import Fraction as F
from itertools import permutations
from collections import Counter
from pl.PROCESS import Ledger, PRICE, STEP, GUARD, RECONFIG, MIGRATE, Decohered

PLANTS = set()     # planted faults, switched on by a check to show it can fail


class Pattern:
    def __init__(self, commit, L0, eta):
        self.key, self.model, self.text, self.nouns = commit.key, commit.model, commit.text, commit.nouns
        self.L, self.eta = F(L0), F(eta)
        self.cut = []                       # contexts named as outside this pattern's scope, in the order met

    def __repr__(self):
        return "%s(L=%s)" % (self.key, self.L)


def start_load(commit, how):
    return F(len(commit.nouns)) if how == "nouns" else F(4)


def support(ctx):
    """C: how many kinds of structure the context can be, among those that fit what was measured. Stipulated."""
    return F(sum(1 for k in ctx.kinds if k.decide()))


class Run:
    KAPPA, CHILDREN = F(2, 5), 3

    def __init__(self, commits, start="nouns", eta=F(1), theta_local=F(12), meta_theta=F(32)):
        self.p = {k.key: Pattern(k, start_load(k, start), eta) for k in commits}
        self.theta_local = F(theta_local)
        self.work = Ledger(theta=F(10 ** 9))
        self.meta = Ledger(theta=F(meta_theta))
        self.children = []                  # (context, load) readings vented at a cut
        self.deposited = F(0)
        self.initial = sum(p.L for p in self.p.values())
        self.decohered = None
        self.log = []

    # ── the books: start + deposited = held in patterns + held in children ──────────────────────────────────────
    def books(self):
        return self.initial + self.deposited == sum(p.L for p in self.p.values()) + sum(l for _, l in self.children)

    def _reconfigure(self, p, ctx, why):
        if "free_reconfig" not in PLANTS:
            self.meta.charge(RECONFIG, PRICE[RECONFIG], "%s at %s: %s" % (p.key, ctx.key, why))
        before = p.L
        p.L = self.KAPPA * before
        share = (before - p.L) / self.CHILDREN
        kids = self.CHILDREN - 1 if "drop_child" in PLANTS else self.CHILDREN
        self.children += [(ctx.key, share)] * kids

    def latch(self, ctx):
        entry = {"context": ctx.key, "cores": [], "reconfigured": [], "theta": [], "mu": [], "vented": []}
        if self.decohered is not None:
            return entry
        try:
            live = [self.p[k] for k in sorted(self.p) if k in ctx.keys and ctx.key not in self.p[k].cut]
            for p in live:
                if "free_guard" not in PLANTS:
                    self.meta.charge(GUARD, PRICE[GUARD], "guard %s at %s" % (p.key, ctx.key))
            C = support(ctx)
            cores = ctx.cores([p.key for p in live])
            entry["cores"] = [tuple(c) for c in cores]
            heavy = set()
            for core in cores:
                loads = {k: self.p[k].L for k in core}
                top = (min if "lightest" in PLANTS else max)(loads.values())
                lead = [k for k in core if loads[k] == top]
                if len(lead) == 1:
                    heavy.add(lead[0])
                else:
                    entry["theta"].append(tuple(core))
            for k in sorted(heavy):         # demand over what the context carries: reconfigure, name the cut
                p = self.p[k]
                self._reconfigure(p, ctx, "clash")
                self.meta.charge(MIGRATE, PRICE[MIGRATE], "name the cut: %s leaves %s's scope" % (ctx.key, k))
                p.cut.append(ctx.key)
                entry["reconfigured"].append(k)
            stalled = {k for core in entry["theta"] for k in core}
            carried = [p for p in live if p.key not in heavy and p.key not in stalled]
            for k in ctx.mu_only([p.key for p in carried]):
                self.meta.charge(MIGRATE, PRICE[MIGRATE], "registered door for %s at %s" % (k, ctx.key))
                entry["mu"].append(k)
            total = sum(p.L for p in carried)
            for p in carried:               # differential propagation: the simpler goes further, and deposits history
                drag = total - p.L
                v = C / (C + p.L + drag)
                p.L += p.eta * v
                self.deposited += p.eta * v
                self.work.charge(STEP, PRICE[STEP], "carry %s through %s" % (p.key, ctx.key))
            for p in carried:               # over the local threshold: vent simplicity, no cut to name
                if p.L > self.theta_local:
                    self._reconfigure(p, ctx, "over theta_local")
                    entry["vented"].append(p.key)
        except Decohered as e:
            self.decohered = (ctx.key, str(e))
        entry["books"] = self.books()
        entry["meta"] = self.meta.total
        self.log.append(entry)
        return entry

    def run(self, ctxs):
        for c in ctxs:
            self.latch(c)
        return self

    def summary(self):
        return {"decohered": self.decohered, "meta": self.meta.total, "work": self.work.total,
                "cuts": {k: tuple(p.cut) for k, p in self.p.items() if p.cut},
                "loads": {k: p.L for k, p in self.p.items()}, "books": all(e["books"] for e in self.log),
                "theta": [(e["context"], c) for e in self.log for c in e["theta"]],
                "children": len(self.children)}


def census(commits, ctxs, **kw):
    """Every order of the contexts. Returns (end states: which patterns were cut where, with counts; decohered count;
    books on every latch of every run)."""
    ends, dec, books = Counter(), 0, True
    for order in permutations(ctxs):
        r = Run(commits, **kw).run(order)
        ends[tuple(sorted((k, tuple(sorted(p.cut))) for k, p in r.p.items() if p.cut))] += 1
        dec += r.decohered is not None
        books &= all(e["books"] for e in r.log)
    return ends, dec, books
