"""domains: six more domains for the bias vector matrix: biology, electronics, psychology, the Daodejing in its own
syntax, computing, economics.

Each domain brings commitments of two kinds, tagged as in Part VI: a fixed reading (a property held by a thing, one
value, one name), and a relational reading (a reading at a cut, in relation, through a frame). Each context lists every
kind of structure that could underlie it, enumerates each kind completely, and checks every structure against what was
measured or computed. The measured numbers carry their sources in the unit that uses them.

The Daodejing lines are entered in classical Chinese (received text), each with a plain gloss. The fixed reading in that
domain is the Analects' 正名, rectifying names. It is Confucius, not Laozi, and is labelled so.
"""
from fractions import Fraction
from itertools import product, permutations
from .bvm import Commitment as C, Kind, Context, alphabet, leftover

one = lambda: iter([0])


# ── commitments ──────────────────────────────────────────────────────────────────────────────────────────────────────
BIOLOGY = [
    C("B_GENE", "classical", "Each gene has its own effect; a trait is their sum", ["gene", "trait", "effect", "property"]),
    C("B_FIT", "classical", "Fitness is a property of a type: a fixed ranking", ["fitness", "type", "property", "ranking"]),
    C("B_KIND", "classical", "A species is a natural kind: interbreeding marks one class", ["species", "kind", "identity", "class"]),
    C("B_NET", "relational", "A trait is a reading of genes in relation", ["trait", "gene", "relation", "reading"]),
    C("B_FREQ", "relational", "Fitness is a reading of a type against its population", ["fitness", "type", "reading", "population"]),
    C("B_RING", "relational", "Kinship is a relation between neighbours, not a class", ["species", "relation", "identity", "neighbour"]),
]
ELECTRONICS = [
    C("E_R", "classical", "Resistance is a property of the part", ["resistance", "part", "property", "value"]),
    C("E_BIT", "classical", "Every wire carries a 0 or a 1", ["bit", "wire", "value", "signal"]),
    C("E_KCL", "both", "Current into a node equals current out", ["current", "node", "quantity"]),
    C("E_OP", "relational", "Resistance is a reading: voltage over current at an operating point", ["resistance", "reading", "rate", "point"]),
    C("E_TH", "relational", "A bit is a reading with thresholds and a refusal band", ["bit", "reading", "threshold", "signal"]),
]
PSYCHOLOGY = [
    C("P_RANK", "classical", "Preferences are a fixed ranking; a choice reads it out", ["preference", "ranking", "choice", "property"]),
    C("P_STORE", "classical", "Memory stores a copy; recall reads it out", ["memory", "copy", "recall", "value"]),
    C("P_INV", "classical", "A choice depends on outcomes, not on how they are described", ["choice", "outcome", "description"]),
    C("P_SET", "relational", "A preference is a reading in its choice set", ["preference", "reading", "choice", "relation"]),
    C("P_CUE", "relational", "Recall is a reconstruction at its cue", ["memory", "reading", "cue", "recall"]),
    C("P_FRAME", "relational", "A choice is a reading of outcomes through their frame", ["choice", "frame", "reading", "outcome"]),
]
DAO = [
    C("Z_ZHENGMING", "classical", "名不正，則言不順；言不順，則事不成。(Analects 13.3: if names are not rectified, speech does "
      "not accord; then affairs fail.) One name, one fixed reality.", ["name", "reality", "identity", "rule"]),
    C("D_NAME", "relational", "道可道，非常道；名可名，非常名。(Daodejing 1: a way that can be told is not the constant way; "
      "a name that can be named is not the constant name.)", ["name", "reading", "way", "constant"]),
    C("D_CONTRAST", "relational", "有無相生，難易相成，長短相形，高下相傾。(Daodejing 2: having and not-having give rise to each "
      "other; long and short shape each other.)", ["contrast", "relation", "length", "reading"]),
    C("D77_HEAVEN", "slogan", "天之道，損有餘而補不足。(Daodejing 77, first half alone, read as a law for everything: the way "
      "of heaven takes from excess to supply lack.)", ["excess", "lack", "flow", "way"]),
    C("D77_HUMAN", "slogan", "人之道…損不足以奉有餘。(Daodejing 77, second half alone, read as a law for everything: the "
      "human way takes from lack to serve excess.)", ["excess", "lack", "accumulation", "way"]),
    C("D77", "relational", "天之道，損有餘而補不足。人之道則不然，損不足以奉有餘。(Daodejing 77 as written: heaven's way "
      "takes from excess to supply lack; the human way is not so.)", ["excess", "lack", "flow", "way", "relation"]),
]
COMPUTING = [
    C("C_VAL", "classical", "An expression has one value", ["expression", "value", "program", "property"]),
    C("C_ASSOC", "classical", "Machine addition is associative", ["addition", "number", "law", "value"]),
    C("C_DEC", "classical", "A program can decide, for every program, whether it halts", ["program", "decision", "halting", "rule"]),
    C("C_WORD", "relational", "A value is a reading in its word size", ["value", "reading", "word", "machine"]),
    C("C_FMT", "relational", "A sum is a reading in its format, rounded at each step", ["addition", "reading", "format", "rounding"]),
    C("C_THETA", "relational", "Some questions about programs must answer theta", ["program", "refusal", "halting", "reading"]),
]
ECONOMICS = [
    C("X_VAL", "classical", "A good's price reflects its intrinsic usefulness", ["price", "value", "good", "property"]),
    C("X_GROW", "classical", "Output can compound at a fixed rate forever", ["growth", "rate", "output", "accumulation"]),
    C("X_BOOK", "both", "Every transaction is a debit and a credit", ["transaction", "books", "quantity"]),
    C("X_MARG", "relational", "Price is a reading at the margin: scarcity against want", ["price", "reading", "margin", "relation"]),
    C("X_FLOW", "relational", "Output is a flow drawn through finite doors", ["output", "door", "flow", "quantity"]),
]
DOMAINS = {"biology": BIOLOGY, "electronics": ELECTRONICS, "psychology": PSYCHOLOGY, "dao": DAO,
           "computing": COMPUTING, "economics": ECONOMICS}


# ── biology ──────────────────────────────────────────────────────────────────────────────────────────────────────────
LAB = {("E", "B"): "black", ("E", "b"): "chocolate", ("e", "B"): "yellow", ("e", "b"): "yellow"}   # Labrador coat colour


def _coat():
    """Labrador coat: E masks B. Additive: each allele state an integer effect in -2..2, colour a function of the sum.
    It fits only if equal sums never need different colours, and different colours never share a sum."""
    def additive():
        for aE, ae, bB, bb in product(range(-2, 3), repeat=4):
            yield {("E", "B"): aE + bB, ("E", "b"): aE + bb, ("e", "B"): ae + bB, ("e", "b"): ae + bb}
    def fits(s):
        return all((s[g] == s[h]) == (LAB[g] == LAB[h]) for g in LAB for h in LAB)
    return Context("coat", "Labrador coat colour", "ee is yellow whatever B; E with B black, with b chocolate", [
        Kind("additive effects", {"B_GENE": True, "B_NET": False}, additive, fits),
        Kind("a table of genes in relation", {"B_GENE": False, "B_NET": True}, lambda: iter([dict(LAB)]),
             lambda s: True)])


def hawk_dove(p, V=2, Cost=4):
    """Fitness of hawk and dove when a share p of the population plays hawk (V = 2, C = 4)."""
    p = Fraction(p)
    HH, HD, DH, DD = Fraction(V - Cost, 2), V, 0, Fraction(V, 2)
    return p * HH + (1 - p) * HD, p * DH + (1 - p) * DD


def _hawkdove():
    cuts = [Fraction(1, 4), Fraction(3, 4)]
    better = [("hawk" if h > d else "dove") for h, d in (hawk_dove(p) for p in cuts)]
    rank = lambda: iter(["hawk", "dove"])
    return Context("hawkdove", "Hawk and dove", "hawk does better at 1/4 hawks, dove at 3/4", [
        Kind("a fixed ranking", {"B_FIT": True, "B_FREQ": False}, rank, lambda top: all(b == top for b in better)),
        Kind("fitness read against the mix", {"B_FIT": False, "B_FREQ": True}, one, lambda s: True)])


def _ring():
    """Five populations round a ring: each interbreeds with its neighbours, and the two ends meet without interbreeding."""
    n = 5
    breeds = lambda i, j: i == j or abs(i - j) == 1
    def partitions(items):
        if not items:
            yield []
            return
        head, rest = items[0], items[1:]
        for p in partitions(rest):
            for i in range(len(p)):
                yield p[:i] + [[head] + p[i]] + p[i + 1:]
            yield [[head]] + p
    def fits(part):
        cls = {x: i for i, block in enumerate(part) for x in block}
        return all((cls[i] == cls[j]) == breeds(i, j) for i in range(n) for j in range(n))
    return Context("ring", "A ring of populations", "each breeds with its neighbours; the ends do not", [
        Kind("species as classes", {"B_KIND": True, "B_RING": False}, lambda: partitions(list(range(n))), fits),
        Kind("kinship as a relation", {"B_KIND": False, "B_RING": True}, one, lambda s: True)])


# ── electronics ─────────────────────────────────────────────────────────────────────────────────────────────────────
DIODE = [(1, 600), (10, 660)]          # (mA, mV): a silicon junction, about 60 mV per tenfold current (kT/q ln 10 at 300 K)
TTL = (Fraction(8, 10), Fraction(2))   # VIL max 0.8 V, VIH min 2.0 V
EDGE = [Fraction(2, 10), Fraction(14, 10), Fraction(31, 10)]   # a slow edge, read at three moments


def _diode():
    ratios = [Fraction(mv, ma) for ma, mv in DIODE]
    return Context("diode", "A diode at two currents", "600 mV at 1 mA, 660 mV at 10 mA", [
        Kind("one resistance", {"E_R": True, "E_OP": False}, one, lambda s: len(set(ratios)) == 1),
        Kind("a reading per operating point", {"E_R": False, "E_OP": True}, one, lambda s: True)])


def _logic():
    def binary():
        yield [0 if v <= TTL[0] else 1 if v >= TTL[1] else None for v in EDGE]
    return Context("logic", "A slow logic edge", "0.2 V, 1.4 V, 3.1 V against TTL thresholds", [
        Kind("every wire a 0 or a 1", {"E_BIT": True, "E_TH": False}, binary, lambda s: None not in s),
        Kind("thresholds with a refusal band", {"E_BIT": False, "E_TH": True}, one, lambda s: True)])


def _node():
    ins, outs = [3, 5], [8]
    return Context("node", "A circuit node", "3 mA and 5 mA in, 8 mA out",
                   [Kind("the node", {"E_KCL": sum(ins) == sum(outs)}, one, lambda s: True)])


# ── psychology ───────────────────────────────────────────────────────────────────────────────────────────────────────
def _decoy():
    """Asymmetric dominance: A chosen over B as a pair; with C (dominated by B) added, B chosen."""
    def rankings():
        return permutations("ABC")
    def fits(r):
        top = lambda menu: min(menu, key=r.index)
        return top("AB") == "A" and top("ABC") == "B"
    return Context("decoy", "A decoy", "A over B as a pair; B once a worse copy of B is added", [
        Kind("a fixed ranking", {"P_RANK": True, "P_SET": False}, rankings, fits),
        Kind("a reading in the choice set", {"P_RANK": False, "P_SET": True}, one, lambda s: True)])


LOFTUS = {"smashed": Fraction(408, 10), "contacted": Fraction(318, 10)}   # mean mph estimates, same film
GLASS = {"smashed": 16, "control": 6}                                      # of 50 each, "yes" to glass never shown


def _recall():
    def stored():
        for v in range(20, 61):                    # one stored speed, read out whatever the cue
            yield v
    fits = lambda v: all(v == est for est in LOFTUS.values()) and GLASS["smashed"] == GLASS["control"]
    return Context("recall", "Recalling a crash", "40.8 mph after 'smashed', 31.8 after 'contacted'; glass recalled", [
        Kind("a stored copy, read out", {"P_STORE": True, "P_CUE": False}, stored, fits),
        Kind("reconstruction at the cue", {"P_STORE": False, "P_CUE": True}, one, lambda s: True)])


FRAMING = {"saved": 72, "die": 22}         # percent choosing the sure programme, same outcomes


def _framing():
    return Context("framing", "Two frames, one choice", "72 % chose the sure programme framed as lives saved, 22 % as deaths", [
        Kind("outcomes only", {"P_INV": True, "P_FRAME": False}, one, lambda s: FRAMING["saved"] == FRAMING["die"]),
        Kind("outcomes through a frame", {"P_INV": False, "P_FRAME": True}, one, lambda s: True)])


# ── the Daodejing ────────────────────────────────────────────────────────────────────────────────────────────────────
def _long_short():
    rod, sets = 5, [[2, 3, 5], [5, 8, 9]]
    long_in = [rod == max(s) for s in sets]                             # read "long" as: the longest of its set
    return Context("longshort", "長短相形: one rod, two sets", "the rod of 5 is longest among 2, 3, 5 and shortest among 5, 8, 9", [
        Kind("one fixed name", {"Z_ZHENGMING": True, "D_CONTRAST": False}, one, lambda s: len(set(long_in)) == 1),
        Kind("names by contrast", {"Z_ZHENGMING": False, "D_CONTRAST": True}, one, lambda s: True)])


def _and_name():
    split = leftover(lambda a, b: a * b, min, alphabet(3))
    return Context("andname", "名可名: one name, two operations", "AND as product and as min split at (1/2, 1/2) on V3", [
        Kind("one name, one operation", {"Z_ZHENGMING": True, "D_NAME": False}, one, lambda s: not split),
        Kind("a name as a reading", {"Z_ZHENGMING": False, "D_NAME": True}, one, lambda s: True)])


def tanks(n=200):
    """Two tanks joined by a pipe, a share 1/8 of the difference passing each latch."""
    a, b = 900, 100
    for _ in range(n):
        flow = (a - b) // 8
        a, b = a - flow, b + flow
    return a, b


INCOME_TOP10 = {1980: 35, 2016: 47}        # US top 10 % share of national income, percent (WID)


def _tanks():
    a, b = tanks()
    levels = abs(a - b) < 900 - 100
    return Context("tanks", "天之道: two tanks", "900 and 100 settle to %d and %d" % (a, b), [
        Kind("flows level out", {"D77_HEAVEN": True, "D77_HUMAN": False, "D77": True}, one, lambda s: levels),
        Kind("flows concentrate", {"D77_HEAVEN": False, "D77_HUMAN": True, "D77": False}, one, lambda s: not levels)])


def _incomes():
    rising = INCOME_TOP10[2016] > INCOME_TOP10[1980]
    return Context("incomes", "人之道: income shares", "US top 10 % share 35 % (1980) to 47 % (2016)", [
        Kind("flows level out", {"D77_HEAVEN": True, "D77_HUMAN": False, "D77": False}, one, lambda s: not rising),
        Kind("flows concentrate", {"D77_HEAVEN": False, "D77_HUMAN": True, "D77": True}, one, lambda s: rising)])


# ── computing ────────────────────────────────────────────────────────────────────────────────────────────────────────
def _overflow():
    u8, u32 = (200 + 100) % 256, (200 + 100) % 2 ** 32
    return Context("overflow", "200 + 100 on two machines", "%d in 8 bits, %d in 32 bits" % (u8, u32), [
        Kind("one value", {"C_VAL": True, "C_WORD": False}, one, lambda s: u8 == u32),
        Kind("a reading per word size", {"C_VAL": False, "C_WORD": True}, one, lambda s: True)])


def _floats():
    left, right = (0.1 + 0.2) + 0.3, 0.1 + (0.2 + 0.3)
    return Context("floats", "Adding in IEEE doubles", "(0.1+0.2)+0.3 = %r, 0.1+(0.2+0.3) = %r" % (left, right), [
        Kind("associative addition", {"C_ASSOC": True, "C_FMT": False}, one, lambda s: left == right),
        Kind("a sum read in its format", {"C_ASSOC": False, "C_FMT": True}, one, lambda s: True)])


def _halting():
    """The diagonal in miniature: d does the opposite of what the decider says about d."""
    def opposite(verdict):
        return {"halts": "loops", "loops": "halts"}.get(verdict)
    def fits(verdict):
        return verdict == "theta" or verdict == opposite(verdict)
    return Context("halting", "A program asked about itself", "d halts exactly when the decider says it loops", [
        Kind("a total decider", {"C_DEC": True, "C_THETA": False}, lambda: iter(["halts", "loops"]), fits),
        Kind("a decider that may answer theta", {"C_DEC": False, "C_THETA": True}, lambda: iter(["halts", "loops", "theta"]), fits)])


# ── economics ────────────────────────────────────────────────────────────────────────────────────────────────────────
USEFUL = {"water": 100, "diamond": 1}      # stylized: how much each matters to survival
PRICE = {"water": 1, "diamond": 1000}      # stylized: what each sells for per unit
MARGINAL = {"water": 0, "diamond": 50}     # stylized: what one more unit adds, where water is plentiful


def _diamond():
    order = lambda d: sorted(d, key=d.get)
    return Context("diamond", "Water and diamonds", "water matters more, diamonds cost more (stylized)", [
        Kind("price follows usefulness", {"X_VAL": True, "X_MARG": False}, one, lambda s: order(PRICE) == order(USEFUL)),
        Kind("price follows the margin", {"X_VAL": False, "X_MARG": True}, one, lambda s: order(PRICE) == order(MARGINAL))])


def solar_wall(rate=(23, 1000), ceiling=8766):
    """Latches (years) of compound growth, whole numbers with a carry, until output passes the ceiling. Sunlight reaching
    Earth in one hour is about a year of present use, so the ceiling is about 8766 times present use."""
    out, carry, years = 1000, 0, 0
    while out < 1000 * ceiling:
        carry += out * rate[0]
        out += carry // rate[1]
        carry %= rate[1]
        years += 1
    return years


HORIZON = 1000                             # "forever", cut at a thousand latches


def _growth():
    years = solar_wall()
    return Context("growth", "Compounding at 2.3 %", "passes all sunlight reaching Earth after %d years" % years, [
        Kind("compound forever", {"X_GROW": True, "X_FLOW": False}, one, lambda s: years > HORIZON),
        Kind("a flow through finite doors", {"X_GROW": False, "X_FLOW": True}, one, lambda s: True)])


def _ledger():
    debits, credits = [40, 60], [100]
    return Context("ledger", "Double entry", "debits 40 + 60, credit 100",
                   [Kind("the books", {"X_BOOK": sum(debits) == sum(credits)}, one, lambda s: True)])


BLOCKS = {"biology": [_coat, _hawkdove, _ring], "electronics": [_diode, _logic, _node],
          "psychology": [_decoy, _recall, _framing], "dao": [_long_short, _and_name, _tanks, _incomes],
          "computing": [_overflow, _floats, _halting], "economics": [_diamond, _growth, _ledger]}


def blocks():
    """Each domain's contexts, built and enumerated."""
    out = {name: [f() for f in fs] for name, fs in BLOCKS.items()}
    for cs in out.values():
        for c in cs:
            for k in c.kinds:
                k.decide()
    return out


STOP = set("""a an the and or not of to in on at by for from with without into over under than then that this these those is
are was were be been has have had it its as if so no any each every one two which who whatever what when where while
their there they them own must can may also only just more most less into upon about against between through same
does done shape shapes give gives rise other""".split())


def auto_nouns(commit):
    """A second way to anchor a commitment: the words of its own English gloss (four letters or more, minus common
    words), taken mechanically. For a Daodejing line, the gloss is the part in brackets."""
    text = commit.text
    if "(" in text:
        text = text[text.index("(") + 1:text.rindex(")")]
        if ":" in text:
            text = text[text.index(":") + 1:]
    words = "".join(ch.lower() if ch.isalpha() else " " for ch in text).split()
    return tuple(sorted({w for w in words if len(w) >= 4 and w not in STOP}))


def all_commitments():
    from .bvm import CLASSICAL, SHARED, RELATIONAL
    return CLASSICAL + SHARED + RELATIONAL + [k for v in DOMAINS.values() for k in v]


def block_census(commits, B, physics, start="degree", snap="hitting", ties="theta", head=None, limit=None):
    """Run the matrix once per order of the domain blocks (each block's contexts kept in their own order).
    Returns (end states with counts, strengths of survivors per order, books on every latch)."""
    from collections import Counter
    from .bvm import Matrix
    names = ["physics"] + list(B)
    groups = dict(B, physics=physics)
    ends, strengths, books = Counter(), [], True
    for i, order in enumerate(permutations(names)):
        if limit and i >= limit:
            break
        M = Matrix(commits, start=start, snap=snap, ties=ties, head=head)
        for name in order:
            M.run(groups[name])
        books &= all(e["books"] for e in M.log)
        ends[tuple(sorted(M.alive))] += 1
        strengths.append({k: M.strength(k) for k in M.alive})
    return ends, strengths, books
