#!/usr/bin/env python3
"""self_web.py: draw the matrix judging itself. Self-commitments on the left (dashed: dropped at the fixed point),
self-contexts on the right, a red line for each membership of a clash core. Writes book/figures/self_web.svg and .png."""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from relmech.selfmatrix import observations, self_contexts, SELF, evolve

sctx = self_contexts(observations())
keys = [k.key for k in SELF]
path = evolve(("degree", "greedy", "first"), sctx)
kept = set.intersection(*(set(s) for s in path[-1][1]))
W, H = 980, 700
short = {"M_DEG": "Start where anchoring puts it", "M_LEVEL": "Start level", "M_HIT": "Snap by the cheapest set",
         "M_GREEDY": "Snap one clash at a time", "M_NEED": "Every drop is needed", "M_ORDER": "Order never matters",
         "M_NEUTRAL": "Counting nouns doesn't matter", "M_NAMEFREE": "Names don't decide",
         "M_FORCE": "Every clash is resolved", "M_THETA": "知不知，上: a tie is theta", "M_TOTAL": "I can judge everything, me too"}
pos = {k.key: (40, 100 + i * 52) for i, k in enumerate(SELF)}
cpos = {c.key: (640, 140 + i * 110) for i, c in enumerate(sctx)}
out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Helvetica, Arial, Noto Sans CJK SC, sans-serif">' % (W, H),
       '<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H),
       '<text x="40" y="40" font-size="20" font-weight="600" fill="#1f2328">Fed into itself, the matrix keeps 6 of its 11 rules, and cannot choose its own start</text>',
       '<text x="40" y="64" font-size="13" fill="#57606a">red: in a clash core of its own runs; dashed: dropped at the fixed point, from every starting rule set and order</text>']
for c in sctx:
    cx, cy = cpos[c.key]
    for core in c.cores(keys):
        for k in core:
            x, y = pos[k]
            out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#cf222e" stroke-width="2" opacity="0.9"/>' % (x + 300, y + 17, cx, cy + 20))
for c in sctx:
    cx, cy = cpos[c.key]
    out.append('<rect x="%d" y="%d" width="300" height="40" rx="8" fill="#f6f8fa" stroke="#57606a"/>' % (cx, cy))
    out.append('<text x="%d" y="%d" font-size="13" fill="#1f2328">%s</text>' % (cx + 12, cy + 25, c.name))
for k in SELF:
    x, y = pos[k.key]
    dash = "" if k.key in kept else ' stroke-dasharray="5 4"'
    fill = "#f0f6ff" if k.key in kept else "#fff8f0"
    out.append('<rect x="%d" y="%d" width="300" height="34" rx="8" fill="%s" stroke="#1f2328" stroke-width="1.2"%s/>' % (x, y, fill, dash))
    out.append('<text x="%d" y="%d" font-size="13" fill="#1f2328">%s</text>' % (x + 12, y + 22, short[k.key]))
out.append('</svg>')
p = os.path.join(ROOT, "book", "figures", "self_web.svg")
open(p, "w").write("\n".join(out))
subprocess.run(["rsvg-convert", "-w", "1960", p, "-o", p[:-4] + ".png"], check=False)
print(p)
