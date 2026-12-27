#!/usr/bin/env python3
"""Erdos #1009: exact E_max(n,t) table for n <= 8.

E_max(n,t) = max edges in an n-vertex graph whose edge-disjoint triangle
packing number nu_3(G) <= t.

For each (n,t) the claimed value E is certified two ways by exhaustive
enumeration in C (code/check.c):
  * witness: some graph with e >= E and nu_3 <= t exists (found by search);
  * upper bound: no graph with e >= E+1 and nu_3 <= t exists
    (all graphs with e >= E+1 enumerated via their complements).
Writes data/results.json with the table and witness edge lists.
"""
import concurrent.futures, json, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TABLE = {
    4: [4, 6],
    5: [6, 7, 10],
    6: [9, 10, 11, 13, 15],
    7: [12, 13, 14, 15, 17, 19, 20, 21],
    8: [16, 17, 18, 19, 20, 21, 24, 26, 28],
}

def run_check(exe, n, t, e0):
    out = subprocess.run([exe, str(n), str(t), str(e0)],
                         check=True, capture_output=True, text=True).stdout.strip()
    found = "found_nu_le_t=1" in out
    checked = int(re.search(r"checked=(\d+)", out).group(1))
    edges = [[int(a), int(b)] for a, b in re.findall(r"\((\d+),(\d+)\)", out)]
    return found, checked, edges

def job(args):
    exe, n, t, emax = args
    found_w, checked_w, edges = run_check(exe, n, t, emax)
    found_u, checked_u, _ = run_check(exe, n, t, emax + 1)
    assert found_w, f"no witness n={n} t={t} E={emax}"
    assert not found_u, f"upper bound fails n={n} t={t} E={emax}"
    assert len(edges) == emax, (n, t, len(edges), emax)
    return n, t, {"emax": emax, "excess_over_mantel": emax - n * n // 4,
                  "witness_edges": edges,
                  "graphs_checked_witness_search": checked_w,
                  "graphs_checked_upper_bound": checked_u}

def main():
    exe = os.path.join(ROOT, "code", "check")
    subprocess.run(["cc", "-O2", "-o", exe, os.path.join(ROOT, "code", "check.c")],
                   check=True)
    jobs = [(exe, n, t, emax) for n, row in TABLE.items() for t, emax in enumerate(row)]
    results = {"table": {}, "mantel_base": {}, "first_deficit_k": {}}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for n, t, entry in pool.map(job, jobs):
            results["table"].setdefault(str(n), {})[str(t)] = entry
            print(f"n={n} t={t} Emax={entry['emax']} excess={entry['excess_over_mantel']}",
                  flush=True)
    for n, row in TABLE.items():
        base = n * n // 4
        results["mantel_base"][str(n)] = base
        # first k with a graph e >= base+k and nu_3 <= k-1
        kstar = None
        for k in range(1, 40):
            t = k - 1
            emax = row[t] if t < len(row) else n * (n - 1) // 2
            if emax >= base + k:
                kstar = k
                break
        results["first_deficit_k"][str(n)] = kstar
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    with open(os.path.join(ROOT, "data", "results.json"), "w") as f:
        json.dump(results, f, indent=2, sort_keys=True)
    print("first_deficit_k:", results["first_deficit_k"])

if __name__ == "__main__":
    main()
