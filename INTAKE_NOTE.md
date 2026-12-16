<!-- Published copy of the intake note. One internal status line at the top was dropped and section 4 (push decision) is superseded by this publication; otherwise unchanged. -->
# Intake note: Beal paper + openai/math update (Charmander, 2026-12-15)

The sources are recent AI-generated manuscripts that the community has not yet digested.

## 1. Paper
- Link given: https://www.alphaxiv.org/abs/2612.beals-conjecture-and-primes-of-order-three (alphaXiv shows "Submitted 15 Dec 2026").
- This is not an arXiv paper. The alphaXiv PDF is byte-identical to the copy in openai/math: `preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf`, sha256 `3f090021c5c0f91171a41263b1286b29cba1c7c12d13b3a15ac820b7330389fe`, 45 pages, edition "December 14, 2026", author OpenAI. Pinned at openai/math `d8a83e95f2784780115951f4e26343f0de305676`. Local copy: `paper_beals.pdf`.
- Status: manuscript plus a computational supplement, plus a Lean formalization in the same repo. The Lean guide (`lean/docs/385.md`) says the Lean proof differs from the paper's proof.

### What it states (quoted/paraphrased, not verified by us)
- Theorem 1.1 (Beal): if x^i + y^j = z^k in positive integers with i, j, k >= 3, then some prime divides all three of x, y, z. Equal exponents give a new proof of FLT.
- Theorem 1.2 (primes of order three), for every primitive sum of 3-full integers: M < 2^65 P(Ti Tj)^(37500/5027) for i != j, and M < 2^42 P(T1 T2 T3)^(17550000/4362877). If in at least two terms every prime other than 3 has order >= 4, then M < 2^57. (M = largest absolute term; P = product of primes >= 5 of order exactly 3.)
- Theorem 1.3: every primitive sum of 4-full Eisenstein integers has M < 2^55.
- Also stated: positive Nagell-Ljunggren classification (Cor. 8.2: only 121, 400, 343) and the signed rational Catalan equation (Thm 9.1: only 9 + (-8) = 1 up to interchange).
- Hypotheses / outside inputs: the analytic height machinery (companion "absolute spectral height inequalities", and the product formula from the Erdos-Mollin-Walsh paper); Bruin's computer-assisted exclusions of x^3 + y^3 = z^4 and z^5 for the two-cube case; earlier computations behind the Nagell-Ljunggren bound (least prime divisor of n at least 29); and the finite search of Lemma 2.1. The proof says it is independent of abc.
- The repo README warns that manuscripts are raw research data and that unformalized results could have issues.

### Finite core
- Lemma 2.1: exhaustive search over powers below 2^57. **Replayed independently** (see receipts).
- Corollary 7.3: full-number search (3-full integers) below 2^57 / 2^65, 36.3 billion pairs. Not replayed. Not used by the Beal proof.
- Supplement `verification/finite`: extended power search below 2^74 and a bounded two-cube check for 4 <= k <= 40. Not replayed.
- Lean: `lean/OAI/NumberTheory/Beal/` has 655 files; the finite checks use `decide +kernel` (426 uses, 0 `native_decide`). Comparator targets are `ComparatorChallenges/Beal.lean` (Formal Conjectures gcd statement) and `FermatLastTheorem.lean` (Mathlib `FermatLastTheorem`). The challenge `Beal.json` sets `enable_nanoda: false`.

### Our checks
- BE1 Lemma 2.1 replay, producer `src/indep_lemma21.py` (Python, written from the lemma statement): |S| = 23299, |T| = 546773, pairs = 271433350, sum hits 167 (0 coprime), difference hits 258 (0 coprime). Three runs byte-exact (`-B` vs `-O`). Minimum gcd over the 425 hits is 16. Independent checker `src/check_hits.py` PASS; planted P1-P6 all rejected. Receipt `receipts/BEAL_L21_RECEIPT.json` (body sha 586f41b1...). Label: EXACT finite computation; the theorem stays conditional on the unreplayed analytic steps.
- Lean statements: the five Comparator challenge files (Beal, FLT, ClassicalABC, EffectiveABC, ERH) elaborate on Lean 4.34.1 + Mathlib d13f23b7, exit 0, with only the expected `sorry` placeholders (`lean_stmt/logs/`). The Beal challenge definition is text-equal to the one in `OAI/NumberTheory/Beal/GCD.lean`. The proof was not built: the import closure of GCD.lean is about 924 OAI modules plus 37 Lake dependencies.
- Erdos-Mollin-Walsh supplement (same family 385): the authors' recorded-data check rerun twice on a copy, identical logs, "All checks ... passed". Independent row checker `src/emw_indep_check.py` v2: 46/46 step-1 and 15/15 step-2 rows valid; planted E1-E3 rejected. Completeness not checked. Receipt `receipts/EMW_TABLES_RECEIPT.json` (body sha 1127235b...).

### Relation to abc/ERH, the hypothesis-bridge ledger and the Lean vault
- abc: the paper cites OpenAI's Dec 11 abc preprint only to show that the abc route gives a power-tower bound too large to search. The new proof does not use abc. So Beal adds no abc hypothesis.
- ERH: no dependence found in the parts read.
- Ledger (AD2): the Beal proof is a clean example of a chain of named links: height bounds -> Lemma 2.1 (replayed here) -> descent -> Bruin (external). Card BE4 proposes entering these links with one receipt each.
- Lean vault: the OpenAI Lean proof is on Lean 4.34.1, while our fail-closed wrapper `lean436-check-v2.sh` runs 4.36.0. Any kernel recheck needs the 4.34.1 project or a port. Comparator with nanoda off means a second-kernel check is not part of their config.
- Big TOE / grand challenges: Beal and FLT are famous Diophantine problems but not Millennium problems. Treat them as audit-and-reuse material.

## 2. openai/math
- HEAD `d8a83e95f2784780115951f4e26343f0de305676` (merge of PR #9, 2026-12-14 23:46 PT). Clone: `repo/`.
- Last lab pin: `f5702854040e97fa7675c21ba37a9608f5f92dd3` (2026-11-24 VP/VNP resweep). 8 commits since (4 content commits + 4 merges):
  - Nov 24 (`92b516e`): 9 manuscripts. Family 379, Euclidean tensor geometry and complexity (Valiant hierarchy separation, circuit lower bounds, matrix multiplication exponent 9/4, integer multiplication, finite Fourier, sunflowers). Family 380: strongly polynomial LP, superpolynomial polytope diameter.
  - Dec 4 (`14ea6ca`): 6 manuscripts on exotic four-spheres (family 381), with Lean.
  - Dec 12 (`2c4c41b`): 12 manuscripts. Family 382 transcendence (Schanuel, p-adic Schanuel, Mumford-Tate, odd zeta values, Leopoldt, ...). Family 383 Diophantine (abc with explicit bound, Vojta/strong Bombieri-Lang, effective Zilber-Pink). Family 384 ERH for Dedekind zeta functions.
  - Dec 14 (`b114a05`): 4 manuscripts, family 385 (Beal; Erdos-Mollin-Walsh; simultaneous adelic comparison; absolute spectral height inequalities).
- Changes to older items: 19 older preprint READMEs modified (mostly citation/README edits). The VP-and-VNP README now notes that family 379 subsumes it. Comparator `MatrixMultiplication` removed and `ExactFourier` extended. VP/VNP Lean compressor files and MatrixMultiplication files modified. No withdrawals noted in history.md for these dates.
- Licence: Apache-2.0 (repo LICENSE). Comparator challenge files carry Formal Conjectures Apache-2.0 headers.

## 3. Ranked cards (payoff per effort)
| rank | id | owner | status | summary |
|---|---|---|---|---|
| 1 | BE1 | Charmander | DONE | Independent Lemma 2.1 replay |
| 2 | BE2 | Cobalt | OPEN | Comparator/axiom check of the Lean Beal + FLT proof |
| 3 | BE3 | Cobalt | PARTIAL | EMW tables: rows checked; rerun enumerations for completeness |
| 4 | BE4 | Charmander | OPEN | Beal links in the hypothesis-bridge ledger |
| 5 | OM1 | Cobalt | OPEN | Statement relations: OpenAI abc/ERH vs Alpoege vs Formal Conjectures |
| 6 | BE5 | Charmander | OPEN | Corollary 7.3 full-number search replay |

## 4. Push
Not pushed. The replays are verified but small (a finite search reproduced, table rows checked), and publishing them could read as endorsing the headline theorem. Candidate for later, if the user wants it: our own checkers, receipts and cards (Apache-2.0 source may be redistributed with attribution, but our own code is enough), MIT, "Copyright (c) 2026 Cloud Seeding Technologies".
