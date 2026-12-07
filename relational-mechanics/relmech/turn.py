"""turn: headings without angles. A heading is a pair (c, s) of fractions with c*c + s*s == 1 exactly.

heading(P, Q) = ((Q*Q - P*P)/(Q*Q + P*P), 2*P*Q/(Q*Q + P*P)): every whole P, Q gives one. Turning by a heading is
multiplying pairs: (c1*c2 - s1*s2, c1*s2 + s1*c2), which stays on the ring exactly, however many times it is done.
"""
from fractions import Fraction


def heading(P, Q):
    d = Q * Q + P * P
    return (Fraction(Q * Q - P * P, d), Fraction(2 * P * Q, d))


def compose(h1, h2):
    (c1, s1), (c2, s2) = h1, h2
    return (c1 * c2 - s1 * s2, c1 * s2 + s1 * c2)


def turn_point(pt, h):
    (x, y), (c, s) = pt, h
    return (x * c - y * s, x * s + y * c)


def on_ring(h):
    return h[0] * h[0] + h[1] * h[1] == 1
