<img src="assets/icon.svg" width="64" height="64" alt="">

# lean-german-law

**Legislative QA linter + verified statutory arithmetic core for German federal law.**

> **Scope note:** Statutes are not mathematical axioms, and a proof checker cannot solve *Auslegung* or *Subsumtion*. This project uses plain XML cross-reference linting plus independent legal review for drafting defects, and restricts Lean 4 / Z3 to the ~5–7% mechanical fringe where the legislator literally writes a mathematical function (tax tariffs, court-fee tables, and cross-amendment fine-cap mappings).

## What is verified here

### 1. Verified statutory arithmetic (Lean 4.36.0 + Z3 5.5.0, zero `sorry`, zero custom `axiom`, zero `native_decide`)
- **GKG § 34 Abs. 1 vs. Anlage 2** ([Section34AndAnlage2.lean](lean/GermanLaw/GKG/Section34AndAnlage2.lean)): Unconditional proof (`sec34_equals_anlage2_for_all_50m_cents`) that the enacted formula in § 34 Abs. 1 and all 42 rows of Anlage 2 agree at **every single cent from €0.01 to €500,000.00** (all 50,000,000 values).
- **ErbStG §§ 10, 13c, 15–17, 19** ([Rules.lean](lean/GermanLaw/ErbStG/Rules.lean), [Theorems.lean](lean/GermanLaw/ErbStG/Theorems.lean)): Universal non-decreasing monotonicity and 75% marginal bound for § 19 Abs. 1 + Abs. 3; witness proof of the § 13c Abs. 1 S. 2 cliff at €89,999,999 → €90,000,000 (15% → 0%); 1,200/1,200 exact agreement of the compiled Lean binary (`germanlaw_eval`) against `lexifina/lean-tax-models`.
- **EStG § 32a (VZ 2026)** ([Section32a.lean](lean/GermanLaw/EStG/Section32a.lean)): Universal monotonicity across all 5 tariff zones; 500/500 exact agreement of the compiled Lean binary against independent high-precision `Decimal`.
- **EnWG § 95 Abs. 1–2 cross-amendment fine-cap proof** ([Section95Amendment.lean](lean/GermanLaw/EnWG/Section95Amendment.lean)): Models the March 2026 vs. Nov 30, 2026 renumbering (`BGBl. 2026 I Nr. 364`), proving that the § 5f inspection offence lost its €50,000 express cap (dropping 50× to €1,000 under § 17 OWiG) while the § 5d reporting offence (`Nr. 3f`) literally matches both €10M/€7M and €50,000 before *lex specialis*.

### 2. Live drafting defects found in current German federal law (XML linting + adversarial legal review)
See [reports/german_federal_law_confirmed_faults.md](reports/german_federal_law_confirmed_faults.md) for full pinned SHA-256 XML evidence, BGBl citations, and rejected false positives:
- **EnWG § 95 Abs. 2 Nr. 1 & Nr. 6 (10 days old, BGBl. 2026 I Nr. 364):** Missed `3f → 3g` renumbering causes a 50× fine-cap drop on § 5f inspections (`€50,000 → €1,000`) and a literal €10M vs. €50k overlap on `Nr. 3f` (plus phantom `Nr. 2a, 2b` and repealed `Abs. 1b`).
- **EnWG § 95 Abs. 1 Nr. 4b, 4c & § 91 Abs. 1 Nr. 4 (BGBl. 2025 I Nr. 283):** Missed `§ 35h → § 35j` renumbering leaves €100,000 gas-storage fines citing non-existent `§ 35h Abs. 7 S. 1` and wrong `§ 35h Abs. 2 S. 1`.
- **AWaffV § 34 Nr. 11:** Active fine citing repealed `§ 12 Abs. 2 S. 2 AWaffV` (real sanction gap since 01.09.2020; `§ 58 Abs. 23 WaffG` only saves Abs. 4–6).
- **EnergieStV § 111 Abs. 1 Nr. 17:** Cites `§ 101 Abs. 4 Satz 2`, which did not exist in the saved 2012 version under `§ 112 Abs. 3` (BGBl final check noted).

## Reproduce

```bash
# Build all Lean 4 proofs, AxiomCheck gate, and evaluation binary
cd lean && lake build

# Run Z3 SMT audit + compiled Lean binary differential oracle (1,700 cases)
cd .. && .venv/bin/python scripts/z3_audit_and_benchmark.py
```
