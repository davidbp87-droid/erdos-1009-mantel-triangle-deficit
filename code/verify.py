#!/usr/bin/env python3
"""Adversarial verification for Erdos #1009 package (independent implementation).

- Recomputes nu_3 of every witness by brute-force triangle packing (Python).
- Recomputes the whole E_max table for n <= 6 by enumerating all labelled
  graphs in Python and compares with data/results.json.
- Negative controls: edge- vs vertex-disjoint packing, Sauer's example,
  tampered witness.
Exits nonzero on any failure.
"""
import itertools, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAIL = []

def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        FAIL.append(name)

def nu3(n, edges):
    eset = {tuple(sorted(e)) for e in edges}
    tris = [set(itertools.combinations(t, 2))
            for t in itertools.combinations(range(n), 3)
            if all(e in eset for e in itertools.combinations(t, 2))]
    best = 0
    def rec(i, used, cnt):
        nonlocal best
        best = max(best, cnt)
        if i == len(tris) or cnt + (len(tris) - i) <= best:
            return
        if not (tris[i] & used):
            rec(i + 1, used | tris[i], cnt + 1)
        rec(i + 1, used, cnt)
    rec(0, set(), 0)
    return best

def main():
    data = json.load(open(os.path.join(ROOT, "data", "results.json")))
    for ns, row in sorted(data["table"].items()):
        n = int(ns)
        for ts, entry in sorted(row.items(), key=lambda kv: int(kv[0])):
            t = int(ts)
            edges = [tuple(e) for e in entry["witness_edges"]]
            check(f"n={n} t={t}: witness e == Emax == {entry['emax']}",
                  len(edges) == entry["emax"] and len(set(edges)) == len(edges))
            check(f"n={n} t={t}: witness nu_3 <= t (brute force)",
                  nu3(n, edges) <= t)
    # independent full enumeration for n <= 6
    for n in range(4, 7):
        all_edges = list(itertools.combinations(range(n), 2))
        emax = {}
        for mask in range(1 << len(all_edges)):
            edges = [all_edges[i] for i in range(len(all_edges)) if mask >> i & 1]
            v = nu3(n, edges)
            if len(edges) > emax.get(v, -1):
                emax[v] = len(edges)
        # E_max(n,t) is nondecreasing in t; fill from exact-nu maxima
        row = []
        cur = 0
        for t in range(max(emax) + 1):
            cur = max(cur, emax.get(t, 0))
            row.append(cur)
        claimed = [data["table"][str(n)][str(t)]["emax"] for t in range(len(row))]
        check(f"n={n}: Python enumeration table == claimed {claimed}", row == claimed)
    # controls
    two_tri_share_vertex = [(0,1),(1,2),(0,2),(0,3),(3,4),(0,4)]
    check("control: two triangles sharing a vertex: nu_3 == 2 (edge-disjoint)",
          nu3(5, two_tri_share_vertex) == 2)
    check("control: K4 nu_3 == 1", nu3(4, list(itertools.combinations(range(4), 2))) == 1)
    check("control: K5 nu_3 == 2", nu3(5, list(itertools.combinations(range(5), 2))) == 2)
    # Sauer example r=4: K_{4,4,4} plus K4 on last part, n=12
    parts = [range(0,4), range(4,8), range(8,12)]
    sauer = [(a,b) for i in range(3) for j in range(i+1,3)
             for a in parts[i] for b in parts[j]]
    sauer += list(itertools.combinations(parts[2], 2))
    check("control: Sauer r=4 edges == floor(144/4)+18", len(sauer) == 36 + 18)
    # nu_3(Sauer) by ILP packing (scipy/HiGHS), independent of the C search
    import numpy as np
    from scipy.optimize import milp, LinearConstraint, Bounds
    from scipy.sparse import lil_matrix
    eset = set(sauer)
    tris = [t for t in itertools.combinations(range(12), 3)
            if all(e in eset for e in itertools.combinations(t, 2))]
    eidx = {e: i for i, e in enumerate(sauer)}
    A = lil_matrix((len(sauer), len(tris)))
    for j, t in enumerate(tris):
        for e in itertools.combinations(t, 2):
            A[eidx[e], j] = 1
    res = milp(c=-np.ones(len(tris)), integrality=np.ones(len(tris)),
               bounds=Bounds(0, 1),
               constraints=LinearConstraint(A.tocsr(), -np.inf, np.ones(len(sauer))))
    check("control: Sauer r=4 nu_3 <= 17 (deficit >= 1, ILP)",
          int(round(-res.fun)) <= 17)
    # tamper control
    entry = data["table"]["8"]["3"]
    tampered = entry["witness_edges"][:-1]
    check("control: tampered witness (edge removed) has e != Emax",
          len(tampered) != entry["emax"])
    check("first_deficit_k == {4:2, 5:3, 6:4, 7:5, 8:7}",
          data["first_deficit_k"] == {"4":2,"5":3,"6":4,"7":5,"8":7})
    if FAIL:
        print("VERIFY FAIL:", FAIL)
        sys.exit(1)
    print("VERIFY PASS")

if __name__ == "__main__":
    main()
