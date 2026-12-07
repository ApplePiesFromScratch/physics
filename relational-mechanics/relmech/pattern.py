"""pattern: the useful pattern's six clauses as rules (after rate-calculus guide 26), in whole numbers.

A field of G0 units is shared by patterns. Each latch the pattern with the earliest due mark is served (ties: lighter
loaded history first). Served, it takes `take` units from the field into its loaded history L (UP1), its due mark moves
on by (C + L + D)/C (UP2: demand set by history; UP3: so the simplest goes fastest), where D is the loaded history of
other patterns met in shared cells (UP4: drag, from contact, never declared). Past THETA it keeps KEEP/16 of L and vents
the rest to the field (UP5), and after each service it vents vent_num/vent_den of L (UP6).
Books: field + every L == G0, every latch. A take the field cannot cover lays nothing: refused by name, counted.
"""
from fractions import Fraction
from . import core


class Pattern:
    def __init__(self, name, C, cells, take, vent_num, vent_den):
        self.name, self.C, self.cells, self.take, self.vn, self.vd = name, C, set(cells), take, vent_num, vent_den
        self.L, self.due, self.served, self.reconfigs, self.refused = 0, Fraction(0), 0, 0, 0


class Flux:
    THETA, KEEP = 40, 4

    def __init__(self, G0):
        self.G0, self.field, self.pats, self.latches = G0, G0, [], 0

    def add(self, *a, **k):
        p = Pattern(*a, **k); self.pats.append(p); return p

    def drag(self, p):
        return sum(o.L for o in self.pats if o is not p and o.cells & p.cells)

    def latch(self):
        self.latches += 1
        p = min(self.pats, key=lambda q: (q.due, q.L, q.name))
        if self.field < p.take:
            p.refused += 1; p.due += 1; return core.SHORT
        self.field -= p.take; p.L += p.take; p.served += 1                     # UP1
        p.due += Fraction(p.C + p.L + self.drag(p), p.C)                      # UP2, UP3, UP4
        if p.L > self.THETA:                                                 # UP5
            keep = p.L * self.KEEP // 16; self.field += p.L - keep; p.L = keep; p.reconfigs += 1
        v = p.L * p.vn // p.vd; p.L -= v; self.field += v                    # UP6
        if "noreconfig" in core.PLANTS: pass
        return p.name

    def books(self):
        return self.field + sum(p.L for p in self.pats) == self.G0
