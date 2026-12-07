"""core: places, doors, and the books.

A model here is a set of places, each holding whole numbers (or exact fractions) of one or more quantities. The only
ways a held amount changes are:
  move(q, a, b, n)       one take and one give: n of quantity q leaves place a and arrives at place b
  enter(q, b, n, door)   n arrives at b from outside, through a named door (a feed, a wall, a hand)
  leave(q, a, n, door)   n leaves a for outside, through a named door
There is no "set". So for every quantity, every latch:
  start + entered = held + left
holds by construction. books() checks it. A planted "set" (PLANTS) breaks it at once, which is how a check proves it can
fail. A take bigger than what a place holds is refused by name ("short"), never allowed to go below zero, unless the
quantity is declared signed (momentum is: it can point either way).
"""
from fractions import Fraction

PLANTS = set()            # planted faults switched on by a check, to show the check can fail


class Refusal(str):
    """A named refusal: a value that says why there is no answer. It is not an error and not a number."""


SHORT = Refusal("short")
THETA = Refusal("theta")


class Places:
    def __init__(self, quantities, signed=()):
        self.q = {name: {} for name in quantities}
        self.signed = set(signed)
        self.start = {name: 0 for name in quantities}
        self.entered = {name: {} for name in quantities}
        self.left = {name: {} for name in quantities}
        self.refused = 0

    def put(self, q, place, n):
        """Laying out the start (before the first latch): counted in `start`, so the books know it."""
        self.q[q][place] = self.q[q].get(place, 0) + n
        self.start[q] += n

    def held(self, q, place):
        return self.q[q].get(place, 0)

    def move(self, q, a, b, n):
        if n == 0:
            return n
        if n < 0:
            a, b, n = b, a, -n
        if q not in self.signed and self.q[q].get(a, 0) < n:
            self.refused += 1
            return SHORT
        self.q[q][a] = self.q[q].get(a, 0) - n
        self.q[q][b] = self.q[q].get(b, 0) + n
        return n

    def enter(self, q, b, n, door):
        self.q[q][b] = self.q[q].get(b, 0) + n
        self.entered[q][door] = self.entered[q].get(door, 0) + n
        return n

    def leave(self, q, a, n, door):
        if q not in self.signed and self.q[q].get(a, 0) < n:
            self.refused += 1
            return SHORT
        self.q[q][a] = self.q[q].get(a, 0) - n
        self.left[q][door] = self.left[q].get(door, 0) + n
        return n

    def assign(self, q, place, n):
        """Only for planted faults: setting a value the way most code does. It is here to be caught."""
        self.q[q][place] = n

    def total(self, q):
        return sum(self.q[q].values())

    def books(self, q=None):
        """start + entered = held + left, for one quantity or all of them."""
        names = [q] if q else list(self.q)
        return all(self.start[n] + sum(self.entered[n].values()) == self.total(n) + sum(self.left[n].values()) for n in names)


class Latches:
    """The count of rounds. It is a place like any other, filled by one each round: a comparison quantity, not a clock."""
    def __init__(self):
        self.n = 0

    def tick(self):
        self.n += 1
        return self.n


def F(a, b=1):
    return Fraction(a, b)
