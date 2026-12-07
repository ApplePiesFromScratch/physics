"""mech: bodies on a line. Momentum is the booked quantity; position is what carried momentum adds up to.

Each latch, in this order (the order is part of the rule, and it changes what is kept exactly):
  1. every spring moves momentum between the two places it joins, by its stretch: k * (stretch) from one to the other
     (a spring to a wall takes or gives through the door "wall");
  2. every body's position moves by its momentum over its mass (a rate: momentum compared with mass).
Momentum: start + wall = held, exactly (core.Places). Energy is a reading, not a book. For one body on a spring to a
wall, Q = p*p/m + k*x*x - k*x*p/m is the same at every latch, exactly; the textbook's p*p/m + k*x*x is not.
"""
from fractions import Fraction
from . import core


class Line:
    def __init__(self):
        self.P = core.Places(["mom"], signed=["mom"])
        self.x, self.m, self.springs = {}, {}, []

    def body(self, name, x, m, p=0):
        self.x[name] = Fraction(x); self.m[name] = Fraction(m); self.P.put("mom", name, Fraction(p))

    def spring(self, a, b, k, rest):            # b may be "wall@<position>"
        self.springs.append((a, b, Fraction(k), Fraction(rest)))

    def p(self, name):
        return self.P.held("mom", name)

    def latch(self):
        for a, b, k, rest in self.springs:
            if str(b).startswith("wall@"):
                xb = Fraction(b[5:]); stretch = self.x[a] - xb - rest
                if "set" in core.PLANTS: self.P.assign("mom", a, self.p(a) - k * stretch)   # planted: the usual p -= k*x, with no door
                else: self.P.enter("mom", a, -k * stretch, "wall")
            else:
                stretch = self.x[b] - self.x[a] - rest
                self.P.move("mom", b, a, k * stretch)             # one take, one give: b is pulled back, a forward
        for n in self.x:
            self.x[n] += self.p(n) / self.m[n]

    def collide(self, a, b):
        """Elastic meeting of two bodies: momentum handed from one to the other, so the total cannot move."""
        ma, mb, pa, pb = self.m[a], self.m[b], self.p(a), self.p(b)
        pa2 = ((ma - mb) * pa + 2 * ma * pb) / (ma + mb)
        self.P.move("mom", a, b, pa - pa2)

    def kinetic2(self):                         # twice the kinetic energy: a reading
        return sum(self.p(n) ** 2 / self.m[n] for n in self.x)
