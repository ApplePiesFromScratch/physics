"""fluid: air in a tube or a box, every change a trade at a face between two places, in whole numbers.

Each place holds stuff s and momentum (mx, my). Each latch, every trade reads the places as the latch found them, and all
trades are handed on together afterwards (sweeping faces one after another, each reading the last, makes a still box
drift: that is the planted fault "sweep").
  PUSH  at each face, the crowding on both sides pushes them apart: KP * (s_a + s_b) // 2**SH of momentum taken from the
        left place and given to the right. A place feels the difference of its two faces, so even crowding cancels.
  MOVE  at each face, stuff is carried by the rate there (the two places' momentum over their stuff), from the upwind
        side, with its share of momentum.
  DRAG  at each face, neighbours trade momentum by a share of how much they differ (viscosity, as a trade).
  WALLS at a closed edge, rate carried into the wall is turned round: the wall's push enters through the door "wall".
Books: stuff == start exactly; momentum == start + wall exactly; stuff > 0 in every place.
"""
class Fluid:
    def __init__(self, W, H=1, s0=1000, KP=1, SH=2, KD=1, DSH=4, walls=True):
        self.W, self.H, self.KP, self.SH, self.KD, self.DSH, self.walls = W, H, KP, SH, KD, DSH, walls
        n = W * H; self.s = [s0] * n; self.mx = [0] * n; self.my = [0] * n
        self.s_start = s0 * n; self.m_start = [0, 0]; self.wall_in = [0, 0]; self.spoon_in = [0, 0]; self.latches = 0; self.plant = None

    def i(self, x, y): return y * self.W + x

    def poke(self, x, y, ds=0, dmx=0, dmy=0):
        """Laying out the start: counted, so the books know it."""
        k = self.i(x, y); self.s[k] += ds; self.s_start += ds; self.mx[k] += dmx; self.my[k] += dmy
        self.m_start[0] += dmx; self.m_start[1] += dmy

    def spoon(self, x0, y0, side, n):
        """A spoon: n of momentum put in round a square ring each latch, through the door "spoon" (counted, not set)."""
        for x in range(x0, x0 + side):
            self._in(x, y0, n, 0); self._in(x, y0 + side, -n, 0)
        for y in range(y0, y0 + side):
            self._in(x0 + side, y, n, 1); self._in(x0, y, -n, 1)

    def _in(self, x, y, n, axis):
        k = self.i(x, y)
        if axis == 0: self.mx[k] += n
        else: self.my[k] += n
        self.spoon_in[axis] += n

    def faces(self):
        for y in range(self.H):
            for x in range(self.W - 1): yield (self.i(x, y), self.i(x + 1, y), 0)
        for y in range(self.H - 1):
            for x in range(self.W): yield (self.i(x, y), self.i(x, y + 1), 1)

    def latch(self):
        self.latches += 1
        s, m = self.s, (self.mx, self.my)
        ds = [0] * len(s); dm = ([0] * len(s), [0] * len(s))
        def hand(a, b, axis, ss, mm):                               # one take, one give, handed on after all are read
            ds[a] -= ss; ds[b] += ss; dm[axis][a] -= mm; dm[axis][b] += mm
        # first half: momentum is traded (PUSH, DRAG, WALLS), all read as the latch found them, then handed on.
        # (the same order as the spring: momentum first, then what it carries. Both at once amplifies waves: plant "together")
        for a, b, ax in self.faces():
            push = self.KP * (s[a] + s[b]) >> self.SH                # PUSH: momentum along the face's axis, left to right
            dm[ax][a] -= push; dm[ax][b] += push
            for k in (0, 1):                                         # DRAG: momentum traded by a share of the difference
                d = (m[k][a] - m[k][b]) * self.KD >> self.DSH
                dm[k][a] -= d; dm[k][b] += d
        self.walls_push(s, dm)
        if self.plant != "together":
            for k in range(len(s)): self.mx[k] += dm[0][k]; self.my[k] += dm[1][k]
            dm = ([0] * len(s), [0] * len(s))
        # second half: stuff is carried by the momentum as it now is (MOVE), with its share of momentum
        for a, b, ax in self.faces():
            flow = m[ax][a] + m[ax][b]                               # MOVE: upwind, by the rate at the face
            up, dn = (a, b) if flow > 0 else (b, a)
            q = abs(flow) * s[up] // (2 * (s[a] + s[b])) if s[a] + s[b] else 0
            q = min(q, s[up] // 4)
            if q:
                mq = [m[k][up] * q // s[up] for k in (0, 1)]
                ds[up] -= q; ds[dn] += q
                for k in (0, 1): dm[k][up] -= mq[k]; dm[k][dn] += mq[k]
        for k in range(len(s)):
            s[k] += ds[k]; self.mx[k] += dm[0][k]; self.my[k] += dm[1][k]
        if self.plant == "set":                                      # planted: a value set from a formula of its neighbours
            k = len(s) // 2; s[k] = (s[k - 1] + s[(k + 1) % len(s)]) // 2

    def walls_push(self, s, dm):
        if not self.walls: return                                    # WALLS: an edge pushes its place back with its own crowding (door "wall")
        for y in range(self.H):
            for x, sign in ((0, 1), (self.W - 1, -1)):
                k = self.i(x, y); w = sign * (self.KP * 2 * s[k] >> self.SH); dm[0][k] += w; self.wall_in[0] += w
        if self.H > 1:
            for x in range(self.W):
                for y, sign in ((0, 1), (self.H - 1, -1)):
                    k = self.i(x, y); w = sign * (self.KP * 2 * s[k] >> self.SH); dm[1][k] += w; self.wall_in[1] += w

    def books(self):
        return (sum(self.s) == self.s_start, sum(self.mx) == self.m_start[0] + self.wall_in[0] + self.spoon_in[0], sum(self.my) == self.m_start[1] + self.wall_in[1] + self.spoon_in[1])

    def in_range(self): return min(self.s) > 0

    def peak(self):
        """The place (x) of the most stuff above the mean in the tube's right half: a reading of where a pulse has got to."""
        mean = self.s_start // len(self.s); half = self.W // 2
        return max(range(half, self.W), key=lambda x: (sum(self.s[self.i(x, y)] for y in range(self.H)) - mean * self.H, -x))

    def turning(self, x0, y0, side):
        """The rate carried round a square loop (side places) whose corner is (x0, y0): a reading at that cut."""
        t = 0
        for x in range(x0, x0 + side): t += self.mx[self.i(x, y0)] - self.mx[self.i(x, y0 + side)]
        for y in range(y0, y0 + side): t += self.my[self.i(x0 + side, y)] - self.my[self.i(x0, y)]
        return t
