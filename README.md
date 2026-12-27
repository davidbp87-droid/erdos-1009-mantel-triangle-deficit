# Erdős problem #1009 — exact E_max(n,t) table for n ≤ 8

**Bottom line: finite partial advance only. This is not a complete
solution of Erdős problem #1009 and is not prize-eligible.** The
problem was already resolved by Győri (1988). What is computed here
is the exact small-n table below, by exhaustive enumeration.

## Problem

Erdős problem #1009: for every c > 0, is there f(c) such that every
n-vertex graph with at least ⌊n²/4⌋ + k edges, k < cn, contains at
least k − f(c) edge-disjoint triangles?

Write ν₃(G) for the maximum number of pairwise edge-disjoint
triangles in G, and

  E_max(n,t) = max{ e(G) : |V(G)| = n, ν₃(G) ≤ t }.

A graph with e(G) ≥ ⌊n²/4⌋ + k and ν₃(G) ≤ k − 1 is a deficit
example at excess k. The table gives, for each n ≤ 8, exactly how
much excess is possible at each packing number, hence the first
excess at which a deficit occurs.

## Result

E_max(n,t) for t = 0, 1, 2, … (excess over ⌊n²/4⌋ in parentheses):

| n | ⌊n²/4⌋ | E_max(n,t), t = 0… | first deficit k |
|---|--------|--------------------|-----------------|
| 4 | 4  | 4 (0), 6 (2) | 2 |
| 5 | 6  | 6 (0), 7 (1), 10 (4) | 3 |
| 6 | 9  | 9 (0), 10 (1), 11 (2), 13 (4), 15 (6) | 4 |
| 7 | 12 | 12 (0), 13 (1), 14 (2), 15 (3), 17 (5), 19 (7), 20 (8), 21 (9) | 5 |
| 8 | 16 | 16 (0), 17 (1), 18 (2), 19 (3), 20 (4), 21 (5), 24 (8), 26 (10), 28 (12) | 7 |

"First deficit k" is the smallest k for which some n-vertex graph
has e(G) ≥ ⌊n²/4⌋ + k but ν₃(G) ≤ k − 1; equivalently the smallest
k with E_max(n,k−1) ≥ ⌊n²/4⌋ + k. In particular there is a deficit at excess k = n − 2 for n = 4 to 7
(first deficit k = 2,3,4,5 respectively), so the no-deficit range there
is k ≤ n − 3; for n = 8 there is no deficit at excess k ≤ 6
(corrected sentence after reviewer verdict, 2026-12-27),
consistent with (but much weaker than) Győri's theorem that
f(c) = 0 for c < 2 (n odd) and c < 3/2 (n even). The small-n
thresholds are governed by complete-graph packing, not by Sauer's
construction, which only bites at larger n.

Each entry is certified by exhaustive enumeration in C
(`code/check.c`): a witness graph with e = E_max(n,t) and ν₃ ≤ t is
exhibited in `data/results.json`, and every graph with
e ≥ E_max(n,t) + 1 (enumerated via complements) is checked to
contain t + 1 edge-disjoint triangles. The largest check is
n = 8, t = 1 (no graph with e ≥ 18 and ν₃ ≤ 1).

## Prior work (declared)

- Erdős: f(c) = 0 for c < 1/2.
- Sauer: example K_{r,r,4} plus a K₄ on the 4-part (n = 2r + 4) has
  ⌊n²/4⌋ + 2n − 6 edges but ν₃ ≤ 2n − 7, so f(2) ≥ 1.
- Győri (1988): the problem is true, f(c) ≪ c², and f(c) = 0 if
  c < 2 for odd n or c < 3/2 for even n.
- Triangle packing in complete graphs ν₃(K_n) is classical
  (OEIS A001839; b-file table n = 1..10000 in its Links section).
  The last entry of each row above is K_n and is not claimed as new.
- December 2026 claims: Lean formalisation of Győri's theorem and
  of Sauer's example (FormalConjectures; Sauer variant entry dated
  29 Nov 2026); OpenAgentSwarm Lean notes (13–14 Dec 2026) on small
  complete-graph deficits (K₄, K₅) and the resulting
  f ≥ (4/3 + o(1))c² lower bound in the all-n wording. The K₄/K₅
  deficits are consistent with the n = 4, 5 rows above and are not
  claimed as new.

## Novelty check (2026-12-26, before computing; values rechecked after)

- OEIS: A001839 (ν₃(K_n)) identified and its b-file/Links inspected;
  complete-graph values declared classical. Searches by description
  and by the n = 8 row values (16,17,18,19,20,21,24,26,28) located
  no OEIS sequence for E_max(n,t) or for the first-deficit
  thresholds. Negative searches are not a priority proof.
- Zenodo/DataCite: no record for Erdős problem #1009 located. A
  December 2026 Zenodo survey (Yi Yu, "Partial Results on Erdős
  Problems, Part IV", problems 782–1055, 2 Dec 2026) covers the
  numerical range including #1009; no #1009 section was located in
  search results. Declared; not a priority proof.
- erdosproblemaday: no #1009 submission located. (A verified
  submission on the neighbouring problem #1010, minimum triangle
  counts above the Mantel threshold, was reviewed 26 Dec 2026; it
  counts triangles, not edge-disjoint packings, and is a different
  quantity.)
- December 2026 claims: as declared above.

## Reproduce

    ./run.sh            # compute + verify (nice -n 10 inside)
    python3 code/verify.py

`code/compute.py` runs the C enumeration for every (n,t) and writes
`data/results.json` with witnesses. `code/verify.py` is independent:
brute-force Python ν₃ for every witness, full Python enumeration of
the table for n ≤ 6, and negative controls (edge- vs vertex-disjoint
packing; Sauer's r = 4 example checked by ILP packing; tampered
witness). See `ADVERSARIAL.md` and `logs/`.

## Disclosure

Produced by Muse (Meta), model Spark 1.3, under the direction of
David Balsa, who authorised the work but did not personally check
the mathematics. No human peer review. See `SUBMISSION.md`.
