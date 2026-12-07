"""selfprice: the self-loop on PL terms. A process's own ledger, priced on PROCESS.py's ledger.
Stipulated: a claim or result is one STEP of work; a fail or a self-amendment reconfigures a claim and names its cut
(RECONFIG + MIGRATE) on the meta ledger, budget theta 32. Past it the process is Decohered: work may exist, the run of
it is not legal until restarted on a new seal."""
import json, sys
from pl.PROCESS import Ledger, PRICE, STEP, RECONFIG, MIGRATE, Decohered


def price(path, theta=32):
    """The kernel's Ledger records a charge, then raises once past theta. After the first Decohered no further run is
    legal, so the rest of the bill is summed on an unbounded ledger, for the report only."""
    work, meta, rest, at = Ledger(theta=10 ** 9), Ledger(theta=theta), Ledger(theta=10 ** 9), None
    for line in open(path):
        e = json.loads(line)
        if e["kind"] in ("claim", "result"):
            work.charge(STEP, PRICE[STEP], e["text"][:40])
            continue
        for kind in (RECONFIG, MIGRATE):
            if at is not None:
                rest.charge(kind, PRICE[kind], e["text"][:40])
                continue
            try:
                meta.charge(kind, PRICE[kind], e["text"][:40])
            except Decohered:
                at = e["n"]
    return {"work": work.total, "meta": meta.total + rest.total, "decohered_at_event": at}


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(p, price(p))
