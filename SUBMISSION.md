# Submission — Erdős Problem #55 (finite partial advance)

- Submitter: David Balsa <davidbp87@gmail.com>
- Date: 2026-12-26
- Publication consent: yes
- AI disclosure: prepared with AI assistance (Muse (Meta) Spark 1.3).
  David Balsa authorized this work and did not personally check the
  mathematics. Not peer reviewed.

Exact finite thresholds a₃(M)=M for M≤20, where a₃(M) is the minimum
size of a set A of distinct positive integers whose monochromatic
subset sums cover [1,M] under every 3-colouring. Witness A=[1..M];
lower bounds by CEGAR/HiGHS infeasibility certificates
(solver-trusted, declared) for M=11..20 and independent brute force
for M≤10. #55 is already solved asymptotically by Conlon–Fox–Pham
(2021); this is only the exact finite initial-interval shadow.

Claim, prior work and novelty check: see README.md.
Verification: `./run.sh` (includes negative controls).
This is a finite partial advance only; it does not solve Erdős
Problem #55 and no prize eligibility is claimed.

Repository: https://github.com/davidbp87-droid/erdos-55-finite-ramsey-3-complete
