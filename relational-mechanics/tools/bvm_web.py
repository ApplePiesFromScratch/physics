#!/usr/bin/env python3
"""bvm_web.py: draw the joint bias vector matrix as a web. Commitments left (classical) and right (relational), shared
ones at the foot, contexts in the middle. A line joins a commitment to each context it bears on: red where it sits in a
clash core of the joint model, grey where it met the context and held. A commitment drawn dashed was snapped in every
order of the census. Writes book/figures/bvm_web.svg (and .png if rsvg-convert is present)."""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from relmech.bvm import CLASSICAL, RELATIONAL, SHARED, MODELS, contexts, Matrix

ctxs = contexts()
keys = [k.key for k in MODELS["joint"]]
inc = {(k, c.key) for c in ctxs for core in c.cores(keys) for k in core}
snapped = set(Matrix(MODELS["joint"]).run(ctxs).log and
              {k for e in Matrix(MODELS["joint"]).run(ctxs).log for k in e["snapped"]})

W, H = 980, 720
xL, xC, xR = 40, 400, 700
bw, bh = 240, 34
pos = {}
for i, k in enumerate(CLASSICAL + SHARED):
    pos[k.key] = (xL, 90 + i * 50 + (14 if k in SHARED else 0))
for i, k in enumerate(RELATIONAL):
    pos[k.key] = (xR, 120 + i * 100)
cpos = {c.key: (xC, 110 + i * 82) for i, c in enumerate(ctxs)}

out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif">' % (W, H),
       '<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H),
       '<text x="40" y="40" font-size="20" font-weight="600" fill="#1f2328">Where two models of reality cross: every joint clash runs through a classical commitment</text>',
       '<text x="40" y="64" font-size="13" fill="#57606a">red: in a clash core of the joint model, grey: met and held, dashed box: snapped in all 5,040 orders</text>']
short = {k.key: k.text.split(":")[0] for k in CLASSICAL + RELATIONAL + SHARED}
short.update({"RV": "Values are readings at a cut", "RO": "Order is relational", "TL": "Time is latches along a path",
              "RI": "Identity is a reading", "B": "Books close", "K": "Momentum conserved", "E": "Global energy conserved"})
for c in ctxs:
    cx, cy = cpos[c.key]
    for k in keys:
        if k in c.keys:
            x, y = pos[k]
            sx = x + bw if x < xC else x
            sy = y + bh / 2
            tx = cx if x < xC else cx + 180
            ty = cy + 17
            red = (k, c.key) in inc
            out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="%s" opacity="%s"/>' % (
                sx, sy, tx, ty, "#cf222e" if red else "#8c959f", 2.2 if red else 1, 0.95 if red else 0.55))
for c in ctxs:
    cx, cy = cpos[c.key]
    out.append('<rect x="%d" y="%d" width="180" height="34" rx="8" fill="#f6f8fa" stroke="#57606a"/>' % (cx, cy))
    out.append('<text x="%d" y="%d" font-size="13" text-anchor="middle" fill="#1f2328">%s</text>' % (cx + 90, cy + 22, c.name))
for k in CLASSICAL + RELATIONAL + SHARED:
    x, y = pos[k.key]
    w = bw
    dash = ' stroke-dasharray="5 4"' if k.key in snapped else ""
    fill = {"classical": "#fff8f0", "relational": "#f0f6ff", "both": "#f6f8fa"}[k.model]
    out.append('<rect x="%d" y="%d" width="%d" height="%d" rx="8" fill="%s" stroke="#1f2328" stroke-width="1.2"%s/>' % (x, y, w, bh, fill, dash))
    label = "%s  %s" % (k.key, short[k.key])
    out.append('<text x="%d" y="%d" font-size="12.5" fill="#1f2328">%s</text>' % (x + 10, y + 22, label))
out.append('<text x="%d" y="78" font-size="13" font-weight="600" fill="#9a6700">classical</text>' % xL)
out.append('<text x="%d" y="108" font-size="13" font-weight="600" fill="#0969da">relational</text>' % xR)
out.append('<text x="%d" y="%d" font-size="13" font-weight="600" fill="#57606a">shared by both models</text>' % (xL, pos["L"][1] - 8))
out.append('</svg>')
os.makedirs(os.path.join(ROOT, "book", "figures"), exist_ok=True)
p = os.path.join(ROOT, "book", "figures", "bvm_web.svg")
open(p, "w").write("\n".join(out))
try:
    subprocess.run(["rsvg-convert", "-w", "1960", p, "-o", p[:-4] + ".png"], check=True)
except Exception:
    pass
print(p)
