"""Independent Python reference for assets/dl-live.js. Works with angles (fractions of a turn), not pulse numbers.
python3 materials/dl_reference.py            prints the five rungs and every rotation
python3 materials/dl_reference.py --check    compares with node on every setting, tests the claims, then plants faults"""
import json, math, pathlib, subprocess, sys
from fractions import Fraction as F
from itertools import accumulate
R = pathlib.Path(__file__).resolve().parent.parent
GAPS = {"bell5": "22323", "bell7": "2212221", "t332": "332332", "clave": "33424"}
FEET = {12: (2, 3, 4, 6), 16: (2, 4, 8)}
UPPER = {12: ("none", "e2", "e3", "e4", "e6", "bell5", "bell7"), 16: ("none", "e2", "e4", "e8", "t332", "clave")}
def widths(u, n):
    if u == "none": return []
    if u in GAPS:
        g = [int(c) for c in GAPS[u]]; assert sum(g) == n; return g
    return [n // int(u[1:])] * int(u[1:])
def angles(g, n, rot=0):
    return {(F(a + rot, n)) % 1 for a in accumulate([0] + g[:-1])} if g else set()
def wait(m):
    """longest arc with no meeting strictly inside it"""
    if not m: return None
    return max(min(((b - a) % 1 or 1) for b in m) for a in m)
def run(n, feet, u, rot, bpm):
    g = widths(u, n); up = angles(g, n, rot); st = {F(k, feet) for k in range(feet)}
    m = up & st; w = wait(m)
    return [len(m), len(up - st), None if w is None else int(w * n), g, len(g) > 0 and len(set(g)) == 1, round(240000 / bpm / n, 6)]
CASES = [(n, f, u, r, b) for n in FEET for f in FEET[n] for u in UPPER[n] for r in range(n) for b in range(50, 131, 5)]
if "--check" in sys.argv:
    js = f"const D=require('./assets/dl-live.js');const c={json.dumps(CASES)};console.log(JSON.stringify(c.map(([cycle,feet,upper,rot,bpm])=>{{const r=D.run({{cycle,feet,upper,rot,bpm}});return [r.meet.length,r.alone,r.wait,r.gaps,r.even,+r.pulseMs.toFixed(6)]}})))"
    node = json.loads(subprocess.run(["node", "-e", js], cwd=R, capture_output=True, text=True, check=True).stdout)
    mine = [run(*c) for c in CASES]
    diff = lambda other: [c for c, a, b in zip(CASES, other, mine) if a[:5] != b[:5] or abs(a[5] - b[5]) > 1e-4]
    assert len(node) == len(mine) and not diff(node), diff(node)[:5]
    # claims made on the pages, over the whole range
    for n in FEET:
        for f in FEET[n]:
            for u in UPPER[n]:
                if u[0] == "e":
                    k = int(u[1:]); cs = [run(n, f, u, r, 80)[0] for r in range(n)]
                    assert cs[0] == math.gcd(f, k) and set(cs) <= {0, math.gcd(f, k)}, (n, f, u, cs)
    bell = [run(12, 4, "bell7", r, 80)[0] for r in range(12)]; clave = [run(16, 4, "clave", r, 80)[0] for r in range(16)]
    assert sorted(set(bell)) == [2, 3] and bell.count(3) == 4 and set(clave) == {0, 1, 2}, (bell, clave)
    for n in FEET:  # rotating never changes the gaps or the number of strokes
        for u in UPPER[n]: assert len({(tuple(run(n, 4, u, r, 80)[3]), sum(run(n, 4, u, r, 80)[:2])) for r in range(n)}) == 1
    bad = json.loads(json.dumps(node)); i = CASES.index((12, 4, "bell7", 0, 80)); bad[i][0] += 1; assert diff(bad) == [CASES[i]]
    GAPS["bell7"] = "2221221"; shifted = [run(*c) for c in CASES]; GAPS["bell7"] = "2212221"
    assert any(a != b for a, b in zip(shifted, mine))
    print("agree on", len(mine), "settings; gcd, bell and rotation claims hold; planted faults caught")
else:
    for c in [(12, 4, "none", 0, 80), (12, 4, "e2", 0, 80), (12, 2, "e3", 0, 80), (12, 4, "e3", 0, 80), (12, 4, "bell7", 0, 80)]: print(c, run(*c))
    for n, u in ((12, "bell7"), (12, "bell5"), (16, "clave"), (16, "t332")): print(u, "over 4, by start:", [run(n, 4, u, r, 80)[0] for r in range(n)])
