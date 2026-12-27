# Adversarial verification — #1009

Primary computation: C exhaustive enumeration (`code/check.c`) —
for each (n,t), witness search at e ≥ E_max(n,t) and upper-bound
check that no graph with e ≥ E_max(n,t)+1 has ν₃ ≤ t, enumerating
graphs by their complements.

Second implementation: `code/verify.py` (pure Python brute-force
triangle packing; ILP packing via scipy/HiGHS for the Sauer control).

Checks performed (all PASS, see `logs/verify.log`):

- Every witness in `data/results.json`: edge count equals the
  claimed E_max(n,t), edges distinct, ν₃ ≤ t by brute force.
- Full Python enumeration of all labelled graphs for n ≤ 6
  reproduces the claimed table rows exactly.
- Negative controls:
  - Two triangles sharing a vertex have ν₃ = 2 (edge-disjoint, not
    vertex-disjoint, packing — the distinction the problem needs).
  - ν₃(K₄) = 1, ν₃(K₅) = 2 (classical, OEIS A001839).
  - Sauer's example at r = 4 (n = 12): e = ⌊144/4⌋ + 18,
    ν₃ ≤ 17 by ILP, i.e. deficit ≥ 1 at excess 18, as in the
    literature.
  - Tampered witness (one edge removed) is detected.
- First-deficit thresholds derived from the table:
  n = 4…8 → k = 2, 3, 4, 5, 7.
- Edge cases: t = 0 row is Mantel's theorem (E_max(n,0) = ⌊n²/4⌋),
  recovered by enumeration; last entry of each row is K_n with
  ν₃(K_n) from A001839.

Limitations: upper bounds for n = 7, 8 rest on the C enumeration
(complement enumeration counts are recorded in
`data/results.json`); the independent Python check is exhaustive
only for n ≤ 6 and witness-based above that. No claim is made for
n ≥ 9.
