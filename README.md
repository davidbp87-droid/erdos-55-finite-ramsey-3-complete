# Erdős Problem #55 — exact finite Ramsey 3-complete thresholds a₃(M)=M, M ≤ 20

**Finite partial advance only.** This package does not solve Erdős
Problem #55 (already solved asymptotically, see below), and is not
prize-eligible.

## Problem and prior work (declared)

A set A of integers is Ramsey r-complete if, whenever A is
r-coloured, all sufficiently large integers are monochromatic subset
sums of A. For r>2 Burr–Erdős (1985) had no bounds; Conlon–Fox–Pham
(arXiv:2104.14766, 2021) solved #55 (and #54), constructing
r-Ramsey-complete A with |A∩[1,N]| ≪ r(log N)² for every r≥2 and
showing this is best possible up to constants. The finite shadow
below is for a **set** (distinct elements), as in the catalogue
statement erdosproblems.com/55, and asks about covering an initial
interval [1,M] under *every* colouring — a rigid finite question
whose answer differs sharply from the 2-colour case (#54, where
a₂(M)<M already for M≥12).

## Finite shadow and exact result

Let a₃(M) be the minimum |A|, A a set of positive integers, such that
in every 3-colouring of A, every x ∈ [1,M] is a nonempty
monochromatic subset sum of A. Exact result (`data.csv`):

**a₃(M) = M for every M ≤ 20.**

Witness A=[1..M] covers [1,M] in 3 colours (full colouring
enumeration: `cover.c` gives cover value exactly k for interval
[1..k], k≤18; `adv.c` confirms no bad 3-colouring of [1..20] leaves
any x≤20 uncovered). Lower bound: no set of M−1 distinct positive
integers covers [1,M], for each M=11..20, by CEGAR infeasibility
certificates below; M≤10 by independent brute force over all
A⊆[1,M]. Nothing is claimed for M≥21 (the interval witness and the
lower bound may both fail beyond the computed range; in the
2-colour case the analogous equality breaks at M=12).

## Novelty check (2026-12-26)

Checked before computing: erdosproblems.com/55 statement/status
(SOLVED; Conlon–Fox–Pham as above); erdosproblemaday.com board
dated 2026-12-26 (#55 SOLVED, prize $250; no December 2026
submission on this finite function located); Zenodo/DataCite and
web search for December 2026 claims (none located for a₃(M));
OEIS search by description (no matching sequence located, hence no
b-file/Links match could be checked — this limitation is declared).
Absence of a located source is not proof none exists; no priority
claim is made. This problem is not untouched in substance.

## Method and exactness

Upper bound: witness [1..M], verified from the definition by
enumerating all 3-colourings (`cover.c`, `adv.c`; independently in
pure Python for k≤12 in `verify_independent.py`).

Lower bounds are CEGAR infeasibility certificates, solver-trusted
(HiGHS via scipy.optimize.milp, declared): to show no A with
|A|≤M−1 covers [1,M], the master ILP chooses y_a∈{0,1}, a∈[1,M]
(elements >M are useless for sums ≤M), |A|≤M−1, 1∈A. Each cut
comes from a colouring χ of [1,M] and x∈[1,M]: any valid A,
coloured by χ, must contain a χ-monochromatic subset summing to x,
hence must fully contain at least one such subset S; encoded with
auxiliary z_S≤y_a (a∈S), Σz_S≥1. Cuts are generated from colourings
defeating the current candidate (found by `adv.c` full enumeration),
extended arbitrarily to [1,M]\A (any extension gives a valid cut).
Master infeasibility proves no such A exists, modulo HiGHS
correctness. Deterministic seed 20261226.

Adversarial verification: `verify_independent.py` brute-forces
a₃(M)=M for M≤10 over all A⊆[1,M] (independent of CEGAR),
recomputes interval cover values k≤12 in pure Python, and includes
negative controls ([1,2,3,4] covers only [1,4] in 3 colours; a set
without 1 covers nothing). `./run.sh` compiles `cover.c`/`adv.c`,
recomputes interval covers k=12..18, runs the Python verifier,
checks the [1..20] witness by full enumeration, reruns CEGAR for
M=11..20 (nice -n 10; several minutes), and checks SHA256SUMS.
Clean-copy run: PASS.

## Authorship and disclosure

- Author / submitter: David Balsa <davidbp87@gmail.com>
- Publication consent: yes
- AI disclosure: produced with AI assistance, Muse (Meta) Spark 1.3.
  David Balsa authorized this work and did not personally check the
  mathematics. Not peer reviewed.

## Correction and reviewer note (Erdős Problem a Day review, 2026-12-27, submission m5t0k1: VERIFIED)

(1) Code correction: `cegar.py` previously treated every non-success
HiGHS result, including a solver time limit, as infeasibility — the bug
that refuted the companion #54 table. It now accepts only HiGHS/scipy
status 2 as infeasible; any other non-optimal status is reported as
UNKNOWN (and `run.sh` fails unless every threshold prints INFEASIBLE).
(2) Reviewer extension, cited not claimed: the reviewer states
a₃(M) = M holds exactly for M ≤ 41, with a₃(42) = 41, via: x must lie in
A whenever {1..x−1} has a 3-colouring avoiding x as a one-colour sum,
so one SAT call per x replaces the CEGAR runs; the upper bound is from
one-element sums. That extension to M = 41/42 is the reviewer's
(2026-12-27) and is not claimed as computed here; this package's own
claim remains M ≤ 20. Still finite/partial, no prize.
