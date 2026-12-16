# qforge-lab-beal-openai-intake

Independent, CPU-only intake of the paper **"Beal's conjecture and primes of order three"** (OpenAI, December 14, 2026 edition)
and of the [openai/math](https://github.com/openai/math) repository update that published it, pinned at openai/math commit
`d8a83e95f2784780115951f4e26343f0de305676`. The paper PDF has sha256
`3f090021c5c0f91171a41263b1286b29cba1c7c12d13b3a15ac820b7330389fe` (45 pages) and is byte-identical to the copy in
`openai/math/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf`.

The paper, its supplements and the openai/math contents are by their authors and are **not redistributed here**
(openai/math is Apache-2.0; download it from the pinned commit). This repository contains only our own replay code,
checkers, outputs, receipts, logs and cards.

## Key results (node-a, CPU only)

| Check | Result | Evidence |
|---|---|---|
| Lemma 2.1 of the paper: exhaustive search over powers below 2^57, replayed by our own Python implementation written from the lemma statement | **EXACT finite computation**: \|S\| = 23,299, \|T\| = 546,773, pairs = 271,433,350, sum hits 167 (0 coprime), difference hits 258 (0 coprime); minimum gcd over the 425 hits is 16. Three runs byte-exact (`-B` and `-B -O`) | `src/indep_lemma21.py`, `replay/run1..run3/` |
| Independent checker of the recorded hits (regenerates S and T with integer roots, re-verifies every hit, rejects duplicates, recounts all pairs) | **PASS** | `src/check_hits.py`, `replay/run3/checker_strict.json` |
| Planted errors P1-P6 (fake primitive hit, dropped hit, gcd relabelled coprime, duplicate hit, \|S\| off by one, JSON NaN literal) | **6 / 6 rejected** | `replay/planted/` |
| Five Comparator challenge statement files from openai/math (Beal, FermatLastTheorem, ClassicalABC, EffectiveABC, ExtendedRiemannHypothesis) on Lean 4.34.1 + Mathlib d13f23b7 | **5 / 5 elaborate**, exit 0, only the expected `sorry` placeholder warnings | `logs/lean_stmt/` |
| Erdos-Mollin-Walsh supplement (same openai/math family): authors' recorded-data check rerun twice on a copy | identical logs, "All checks of the recorded data and numerical bounds passed." | `replay/emw/check_run1.log`, `check_run2.log` |
| Our independent row checker on the recorded EMW tables | **PASS**: 46 / 46 step-1 rows and 15 / 15 step-2 rows valid; planted E1-E3 rejected | `src/emw_indep_check.py`, `replay/emw/` |

Replayed again from this repository on 2026-12-16 before publishing: the Lemma 2.1 producer output and hit list were
identical to `replay/run3/`, the checker returned PASS, and the EMW row checker returned PASS with `-B` and `-O` identical.

## Scope

- Lemma 2.1 is one finite input of the paper. The paper's analytic height bounds (Theorems 1.2 and 1.3), the descent,
  and the external computer-assisted results it cites were not checked here, so the paper's main theorem keeps its
  status as a recent manuscript under community review.
- Corollary 7.3 (the full-number search over 3-full integers, 36.3 billion pairs) and the supplement's extended search
  below 2^74 were not replayed.
- The Lean proof of Beal's conjecture (about 924 `OAI` modules in its import closure) was not built; only the challenge
  statements were elaborated.
- For the EMW tables, only the recorded rows were checked; completeness of the enumeration was not checked.

## Receipts

`receipts/BEAL_L21_RECEIPT.json` and `receipts/EMW_TABLES_RECEIPT.json` are kept byte-for-byte as recorded, with their
`.sha256` files. They carry internal label fields from the lab's receipt schema; those fields are part of the hashed
content and were left unchanged.

## openai/math changes since the previous lab pin

The previous lab pin was `f5702854` (2026-11-24). Between that and `d8a83e95` openai/math added manuscript families
379-385: Euclidean tensor geometry and complexity, strongly polynomial LP and polytope diameter, exotic four-spheres,
transcendence, Diophantine results (abc with an explicit bound, Vojta / strong Bombieri-Lang, effective Zilber-Pink),
ERH for Dedekind zeta functions, and family 385 (Beal; Erdos-Mollin-Walsh; simultaneous adelic comparison; absolute
spectral height inequalities). Details are in `INTAKE_NOTE.md` section 2.

## Reproduce

```bash
# Lemma 2.1 producer (N = 2^57)
python3 -B src/indep_lemma21.py 144115188075855872 hits_rerun.json

# independent checker on the recorded hits
python3 -B src/check_hits.py replay/run3/hits.json

# EMW row checker: needs the supplement's computations folder from openai/math @ d8a83e95
git clone https://github.com/openai/math && git -C math checkout d8a83e95f2784780115951f4e26343f0de305676
python3 -B src/emw_indep_check.py math/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/verification/computations
```

The producer takes about a minute and the checker a few minutes on one CPU core.

## File map

- `INTAKE_NOTE.md` - full intake note (published copy, one internal status line dropped)
- `src/` - `indep_lemma21.py` (producer), `check_hits.py` (independent checker), `emw_indep_check.py` (v2 row checker) and its earlier slow v1
- `replay/run1..run3/` - producer outputs; `replay/planted/` - planted errors and checker verdicts
- `replay/emw/` - EMW authors' check logs, our row-checker outputs, planted outputs
- `receipts/` - hashed receipts
- `logs/lean_stmt/` - elaboration logs of the five challenge statements
- `cards/` - task cards BE1-BE5 and OM1
- `LICENSE` - MIT

## License

MIT License for our own code, outputs and notes. See [LICENSE](LICENSE). Copyright (c) 2026 Cloud Seeding Technologies.
