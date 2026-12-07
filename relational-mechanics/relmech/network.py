"""network: LACE's four rules on a small wrapping grid, in whole numbers.

  1. walk straight;  2. lay memory where you stand;  3. memory forgets;  4. memory below theta reads as a wall: turn away.
Memory books: start + laid == held + forgotten + cut, every step (laying enters through the door "laid", forgetting
leaves through "forgotten", a hand cutting a hole leaves through "cut"). Headings come from an exact ring (turn.heading),
landed once on the 1/128-cell grid. Randomness is a stated rule: a 32-bit LCG with a seed.
"""
from . import turn

class Rand:
    def __init__(self, seed): self.s = seed & 0xFFFFFFFF
    def next(self, n): self.s = (self.s * 1664525 + 1013904223) & 0xFFFFFFFF; return (self.s >> 8) % n

def ring(n_quarter=12):
    """Headings round the ring: heading(j, n_quarter) for j in 0..n_quarter covers a quarter, mirrored to all four."""
    q = [turn.heading(j, n_quarter) for j in range(n_quarter)]
    out = []
    for c, s in q: out.append((c, s))
    for c, s in q: out.append((-s, c))
    for c, s in q: out.append((-c, -s))
    for c, s in q: out.append((s, -c))
    return [(int(c * 128), int(s * 128)) for c, s in out]           # landed once, at the edge (whole 1/128 cells)

class Lace:
    def __init__(self, W=96, H=72, walkers=700, theta=2621, R=655, lay=328, start=3932, seed=1, use_theta=True):
        self.W, self.H, self.theta, self.R, self.lay_n, self.use_theta = W, H, theta, R, lay, use_theta
        self.mem = [start] * (W * H); self.start_total = start * W * H
        self.laid = self.forgotten = self.cut = 0
        self.rng = Rand(seed); self.RING = ring(); self.N = len(self.RING)
        self.w = [(self.rng.next(W * 128), self.rng.next(H * 128), self.rng.next(self.N)) for _ in range(walkers)]
        self.steps = 0

    def at(self, x, y): return self.mem[(y % self.H) * self.W + (x % self.W)]

    def wall(self, x, y, h, ahead=9):
        dx, dy = self.RING[h % self.N]
        cx, cy = (x + dx * ahead) // 128, (y + dy * ahead) // 128
        return self.use_theta and self.at(cx, cy) < self.theta

    def step(self):
        self.steps += 1; side = self.N // 16
        nw = []
        for x, y, h in self.w:
            if self.wall(x, y, h):
                l, r = not self.wall(x, y, h - side), not self.wall(x, y, h + side)
                if l and not r: h -= side
                elif r and not l: h += side
                else: h += side if self.rng.next(2) else -side
            dx, dy = self.RING[h % self.N]
            x, y = (x + dx) % (self.W * 128), (y + dy) % (self.H * 128)
            i = (y // 128) * self.W + (x // 128)
            add = min(self.lay_n, 65535 - self.mem[i]); self.mem[i] += add; self.laid += add      # rule 2: lay (door "laid")
            nw.append((x, y, h % self.N))
        self.w = nw
        for i, c in enumerate(self.mem):                                                        # rule 3: forget (door "forgotten")
            f = (c * self.R + 32768) >> 16
            self.mem[i] = c - f; self.forgotten += f

    def lay_by_hand(self, x, y, n):
        """A hand laying memory (LACE's stick): through the door \"laid\", so the books know it."""
        i = (y % self.H) * self.W + (x % self.W); add = min(n, 65535 - self.mem[i]); self.mem[i] += add; self.laid += add

    def linked(self, a, b):
        """A reading: can a walk go from place a to place b over ground at or above theta (4 neighbours)?"""
        from collections import deque
        W, H = self.W, self.H; seen = {a}; q = deque([a])
        while q:
            x, y = q.popleft()
            if (x, y) == b: return True
            for nx, ny in (((x + 1) % W, y), ((x - 1) % W, y), (x, (y + 1) % H), (x, (y - 1) % H)):
                if (nx, ny) not in seen and self.at(nx, ny) >= self.theta: seen.add((nx, ny)); q.append((nx, ny))
        return False

    def cut_hole(self, cx, cy, r):
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r, cx + r + 1):
                i = (y % self.H) * self.W + (x % self.W); self.cut += self.mem[i]; self.mem[i] = 0   # door "cut"

    def books(self):
        return self.start_total + self.laid == sum(self.mem) + self.forgotten + self.cut

    def reading(self):
        """The network, read at a cut: share of ground at or above theta (path), and the walled regions ("cells") between."""
        W, H = self.W, self.H; path = sum(1 for c in self.mem if c >= self.theta)
        seen = [False] * (W * H); cells = 0; sizes = []
        for s in range(W * H):
            if seen[s] or self.mem[s] >= self.theta: continue
            cells += 1; stack = [s]; seen[s] = True; n = 0
            while stack:
                i = stack.pop(); n += 1; x, y = i % W, i // W
                for j in (((y) % H) * W + (x + 1) % W, (y % H) * W + (x - 1) % W, ((y + 1) % H) * W + x, ((y - 1) % H) * W + x):
                    if not seen[j] and self.mem[j] < self.theta: seen[j] = True; stack.append(j)
            sizes.append(n)
        return {"path_percent": 100 * path // (W * H), "cells": cells, "cells_of_4_or_more": sum(1 for z in sizes if z >= 4)}
