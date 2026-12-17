"""Cyclic beat drawings shared by the session pages: a ring of pulses and a straight row of pulses."""
import math
from pagelib import *
def at(cx, cy, r, p, n):
    a = 2 * math.pi * p / n - math.pi / 2
    return cx + r * math.cos(a), cy + r * math.sin(a)
def ring(cx, cy, r, n, up, feet, num=True, dot=7):
    """outer dots = upper part (clay), inner dots = feet (green), a bar where both land"""
    q = r * .62
    o = [f'<circle cx="{cx}" cy="{cy}" r="{k:.1f}" stroke="{SOFT}" stroke-width="1.6"/>' for k in (r, q)]
    for p in sorted(set(up) & set(feet)):
        a, b = at(cx, cy, q, p, n), at(cx, cy, r, p, n); o.append(ln(f"M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}", INK, 3))
    for p in range(n):
        for k, s, f, e in ((r, up, CLAY, CLAYI), (q, feet, PRI, DEEP)):
            x, y = at(cx, cy, k, p, n)
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{dot if p in s else 2.2}" fill="{f if p in s else SOFT}" stroke="{e if p in s else SOFT}" stroke-width="1.4"/>')
    t = [T("S", at(cx, cy, r + 17, p, n)[0], at(cx, cy, r + 17, p, n)[1] + 4, str(p + 1), "middle") for p in range(n)] if num else []
    return o, t
def row(x, y, w, n, on, clay=True, h=24):
    """n boxes in a line, filled where a stroke falls"""
    c = w / n
    return [box(x + c * p + 2, y, c - 4, h, ((CLAY if clay else PRI) if p in on else "#FFFFFF"), ((CLAYI if clay else DEEP) if p in on else SOFT), 5) for p in range(n)]
def cards(ps, names, tag, y=46, h=188, s=.88, sub=None):
    n = len(ps); w = (812 - 12 * (n - 1)) / n
    X = [34 + (w + 12) * i for i in range(n)]
    o = [box(X[i], y, w, h, (TINT, CLAYT)[i % 2], (PRI, CLAY)[i % 2], rot=(.3, -.3)[i % 2]) for i in range(n)] + [D(p, X[i] + w / 2 - 60 * (s - .14 * (p == 'adumu')), y + 26 + 22 * (p == 'adumu'), s - .14 * (p == 'adumu'), alt=i % 2 == 1) for i, p in enumerate(ps)]
    return o, [T("L", X[i] + w / 2, y + 20, a, "middle") for i, a in enumerate(names)] + [T("S", X[i] + w / 2, y + h - 10 - (15 if sub else 0), a, "middle") for i, a in enumerate(tag)] + ([T("S", X[i] + w / 2, y + h - 10, a, "middle") for i, a in enumerate(sub)] if sub else [])
BELL7, BELL5, CLAVE = [0, 2, 4, 5, 7, 9, 11], [0, 2, 4, 7, 9], [0, 3, 6, 10, 12]
