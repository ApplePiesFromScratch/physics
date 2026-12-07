"""evidence: three ways from a board to the home, and one of them lies.

Way 0 says it is next to the home (cost 1) and swallows everything (a black hole). Ways 1 and 2 cost 4 and 6 and
deliver. The board sends a message each latch by the way that reads cheapest; the home answers each message that
arrives. Two ways of judging a way:
  "boolean": a way is trusted until a send through it fails. The liar's sends never fail (its link takes the frame).
  "reading": each way has `reach`: laid by an answer that came back through it, halved by silence where an answer was
             due, and fading back to "unknown" (THETA), not to true or false. A way below THETA costs more, in
             proportion. (REN, round 9.)
Books: sent == delivered + swallowed, every latch.
"""
class Ways:
    THETA, LAY = 12000, 20000
    def __init__(self, mode, cost=(1, 4, 6), liar=0, lose_every=0):
        self.lose_every = lose_every                    # an honest way loses every n-th answer (0: never)
        self.mode, self.cost, self.liar = mode, list(cost), liar
        self.reach = [self.THETA] * len(cost); self.trusted = [True] * len(cost)
        self.sent = self.delivered = self.swallowed = 0; self.by = [0] * len(cost)
    def price(self, i):
        if self.mode == "boolean": return self.cost[i] if self.trusted[i] else 10 ** 9
        return self.cost[i] + (0 if self.reach[i] >= self.THETA else (self.THETA - self.reach[i]) // 48)
    def latch(self):
        i = min(range(len(self.cost)), key=lambda j: (self.price(j), j)); self.sent += 1; self.by[i] += 1
        if i == self.liar: self.swallowed += 1; answered = False          # taken by the link: no failure is ever heard
        else: self.delivered += 1; answered = not (self.lose_every and self.sent % self.lose_every == 0)
        if self.mode == "reading":
            if answered: self.reach[i] = min(65535, self.reach[i] + self.LAY)
            else: self.reach[i] //= 2
            for j in range(len(self.cost)):                                 # fade toward unknown, both ways
                r = self.reach[j]
                self.reach[j] = r - (r - self.THETA) // 16 if r > self.THETA else r + (self.THETA - r + 63) // 64
        return i
    def books(self): return self.sent == self.delivered + self.swallowed
