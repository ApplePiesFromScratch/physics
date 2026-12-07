"""share: work shared by response thresholds (the division of labour of social insects), in whole numbers.

Jobs of K kinds arrive at a stated rate (a carry). Each kind's call (stimulus) grows while its jobs wait and falls when
one is taken. A free worker takes a job of a kind when that kind's call is at or over the worker's own threshold for it.
Doing a kind lowers that threshold (by 1/8 of its distance to LOW); not doing it raises it slowly (1/64 of its distance
to HIGH). Books: offered == done + waiting + in hand, every latch. The null: the same with thresholds that never move.
"""
from .carry import Carry
from .network import Rand

class Work:
    LOW, HIGH = 1000, 60000
    def __init__(self, workers=10, kinds=3, arrive=(2, 3), seed=7, learn=True, effort=(4, 9)):
        self.K, self.learn, self.rng = kinds, learn, Rand(seed)
        self.th = [[30000 for _ in range(kinds)] for _ in range(workers)]
        self.call = [0] * kinds; self.wait = [0] * kinds; self.offered = self.done = 0
        self.busy = [0] * workers; self.doing = [None] * workers; self.count = [[0] * kinds for _ in range(workers)]
        self.arrive = Carry(*arrive); self.effort = effort; self.latches = 0
    def latch(self):
        self.latches += 1
        for _ in range(self.arrive.tick()):
            k = self.rng.next(self.K); self.wait[k] += 1; self.offered += 1
        for k in range(self.K):
            if self.wait[k]: self.call[k] += 1500
        for w in range(len(self.th)):
            if self.busy[w]:
                self.busy[w] -= 1
                if not self.busy[w]: self.done += 1; self.doing[w] = None
                continue
            ok = [k for k in range(self.K) if self.wait[k] and self.call[k] >= self.th[w][k]]
            if ok:
                k = min(ok, key=lambda k: (self.th[w][k], k)); self.wait[k] -= 1; self.call[k] = self.call[k] * 3 // 4
                self.busy[w] = self.effort[0] + self.rng.next(self.effort[1]); self.doing[w] = k; self.count[w][k] += 1
                if self.learn: self.th[w][k] -= (self.th[w][k] - self.LOW) // 8
            if self.learn:
                for j in range(self.K):
                    if j != (self.doing[w] if self.doing[w] is not None else -1): self.th[w][j] += (self.HIGH - self.th[w][j]) // 64
    def books(self):
        return self.offered == self.done + sum(self.wait) + sum(1 for d in self.doing if d is not None)
    def specialists(self, share=(3, 4)):
        """Workers who did one kind in at least 3 of every 4 of their jobs: a reading of the counts, at a stated cut."""
        return sum(1 for c in self.count if sum(c) and max(c) * share[1] >= sum(c) * share[0])
