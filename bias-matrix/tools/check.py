"""check: every claim of the bias matrix, with a planted fault that must make it fail where one exists."""
import sys, hashlib, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from itertools import permutations
import plm
from plm import Run, PLANTS
from record.bvm import contexts, MODELS
from record.domains import DOMAINS, blocks, all_commitments

KERNEL = "0554ef0ddd7806e3f79a99d631f44ccdf492915f604718176aa41bc3eee4566d"


def planted(name, fn):
    PLANTS.add(name)
    try:
        return fn()
    finally:
        PLANTS.discard(name)


def kernel(path="pl/PROCESS.py"):
    return hashlib.sha256(open(path, "rb").read()).hexdigest() == KERNEL


def kernel_tampered():
    b = open("pl/PROCESS.py", "rb").read() + b"\n"
    return hashlib.sha256(b).hexdigest() == KERNEL


CTX, B = contexts(), blocks()


def books_all():
    runs = [Run(MODELS[m], start=s).run(CTX) for m in MODELS for s in ("nouns", "uniform")]
    runs += [Run(DOMAINS[d], start="uniform").run(B[d]) for d in DOMAINS]
    return all(e["books"] for r in runs for e in r.log)


def meta_bill(m, s, free=False):
    return Run(MODELS[m], start=s).run(CTX).meta.total


def classical_pays_more():
    return all(meta_bill("classical", s) > meta_bill("relational", s) for s in ("nouns", "uniform"))


def joint_relational_cut():
    r = Run(MODELS["joint"], start="nouns").run(CTX)
    return any(p.model == "relational" and p.cut for p in r.p.values())


def domains_cut_classical_only():
    for d in DOMAINS:
        r = Run(DOMAINS[d], start="uniform").run(B[d])
        if any(p.cut and p.model in ("relational", "both") for p in r.p.values()):
            return False
        if d == "dao" and not (r.p["D77_HEAVEN"].cut and r.p["D77_HUMAN"].cut and not r.p["D77"].cut):
            return False
    return True


def all_decohere_some_order(limit=60):
    names = ["physics"] + list(B); groups = dict(B, physics=CTX)
    for i, order in enumerate(permutations(names)):
        if i >= limit:
            return False
        r = Run(all_commitments(), start="uniform")
        for n in order:
            r.run(groups[n])
        if r.decohered:
            return True
    return False


def heaviest_leads_some_core():
    """Each reconfigured member was the unique heaviest of at least one clash core at that context."""
    for m in ("classical", "joint"):
        r = Run(MODELS[m], start="nouns")
        for c in CTX:
            before = {k: p.L for k, p in r.p.items()}
            e = r.latch(c)
            for k in e["reconfigured"]:
                if not any(k in core and before[k] == max(before[j] for j in core)
                           and sum(before[j] == before[k] for j in core) == 1 for core in e["cores"]):
                    return False
    return True


def decohere_free_two():
    PLANTS.add("free_guard")
    try:
        return planted("free_reconfig", all_decohere_some_order)
    finally:
        PLANTS.discard("free_guard")


CHECKS = [
    ("P1 kernel byte-identical to framework kernel/pl/PROCESS.py (sha256 0554ef0d)", kernel, kernel_tampered, None),
    ("P2 load books close on every latch", books_all, books_all, "drop_child"),
    ("M1 each reconfigured member is the unique heaviest of a clash core (differential propagation)", heaviest_leads_some_core, heaviest_leads_some_core, "lightest"),
    ("P3 classical meta bill > relational, both cuts", classical_pays_more, None, None),
    ("P4 joint, nouns cut: a relational commitment is cut somewhere", joint_relational_cut, joint_relational_cut, "lightest"),
    ("P7 domains: only fixed readings cut; D77 halves cut, D77 whole kept", domains_cut_classical_only, None, None),
    ("P8 all commitments at theta 32 decohere in some order (plant: guards and reconfigurations free)", all_decohere_some_order, decohere_free_two, None),
]

if __name__ == "__main__":
    ok = True
    for name, fn, faulted, plant in CHECKS:
        good = fn()
        if faulted is None:
            caught = "no plant"
        else:
            bad = faulted() if plant is None else planted(plant, faulted)
            caught = "plant caught" if not bad else "PLANT MISSED"
            ok &= not bad
        ok &= good
        print("[%s] %s  (%s)" % ("PASS" if good else "FAIL", name, caught))
    print("verdict", "PASS" if ok else "FAIL")
