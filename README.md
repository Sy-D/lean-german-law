<img src="assets/icon.svg" width="64" height="64" alt="">

# lean-german-law

**Verified statutory arithmetic core (Lean 4 + Z3) & audited drafting defects in German federal law.**

> **Scope note:** Statutes are not mathematical axioms, and a proof checker cannot solve *Auslegung* or *Subsumtion*. This project uses XML cross-reference & structural linting plus independent multi-model legal review against official *Bundesgesetzblatt* (BGBl) texts for drafting defects, and restricts Lean 4 / Z3 to the ~5–7% mechanical fringe where the legislator literally writes a mathematical function (tax tariffs, court/notary fee tables, and cross-amendment fine-cap mappings).

## 1. Verified statutory arithmetic (Lean 4.36.0 + Z3, `45/45` Lake jobs green, zero `sorry`, zero custom `axiom`, zero `native_decide`)

### German Court & Notary Fee Quartet (`GKG`, `RVG`, `GNotKG`, `FamGKG` — 100% cent-exact against `BGBl. 2025 I Nr. 109`)
- **GKG § 34 Abs. 1 vs. Anlage 2** ([Section34AndAnlage2.lean](lean/GermanLaw/GKG/Section34AndAnlage2.lean)): Unconditional proof (`sec34_equals_anlage2_for_all_50m_cents`) across **all 50,000,000 cents** (€0.01 to €500,000.00; 42 statutory rows).
- **RVG § 13 Abs. 1 vs. Anlage 2** ([Section13AndAnlage2.lean](lean/GermanLaw/RVG/Section13AndAnlage2.lean)): Unconditional proof (`rvg_sec13_equals_anlage2_for_all_50m_cents`) across **all 50,000,000 cents** (€0.01 to €500,000.00; 42 statutory rows).
- **GNotKG § 34 Abs. 2 (Tabelle A & Tabelle B) vs. Anlage 2** ([Section34AndAnlage2.lean](lean/GermanLaw/GNotKG/Section34AndAnlage2.lean)): Unconditional proofs for **both** Tabelle A (7 bands) and Tabelle B (11 bands up to >€30M) across **all 300,000,000 cents** (€0.01 to €3,000,000.00; 92 rows × 2 tables), plus unbounded cross-statute equivalence `gnotkg_feeA_eq_gkg_fee : ∀ v, feeA v = GKG.gebuehrParagraph34Cent v`.
- **FamGKG § 28 Abs. 1 vs. Anlage 2** ([Section28AndAnlage2.lean](lean/GermanLaw/FamGKG/Section28AndAnlage2.lean)): Unconditional proof across **all 50,000,000 cents** (42 rows), plus unbounded cross-statute equivalence `famgkg_eq_gkg_fee : ∀ v, feeCent v = GKG.gebuehrParagraph34Cent v`.

### Tax Tariffs & Amendment Semantics
- **ErbStG §§ 10, 13c, 15–17, 19** ([Rules.lean](lean/GermanLaw/ErbStG/Rules.lean), [Theorems.lean](lean/GermanLaw/ErbStG/Theorems.lean)): Universal non-decreasing monotonicity and 75% marginal bound for § 19 Abs. 1 + Abs. 3; witness proof of the § 13c Abs. 1 S. 2 cliff at €89,999,999 → €90,000,000 (15% → 0%); 1,200/1,200 exact agreement of `germanlaw_eval` against `lexifina/lean-tax-models`.
- **EStG § 32a (VZ 2026)** ([Section32a.lean](lean/GermanLaw/EStG/Section32a.lean)): Universal monotonicity across all 5 tariff zones; 500/500 exact agreement against independent high-precision `Decimal`.
- **EnWG § 95 Abs. 1–2 cross-amendment fine-cap proof** ([Section95Amendment.lean](lean/GermanLaw/EnWG/Section95Amendment.lean)): Models the March 2026 vs. Nov 30, 2026 renumbering (`BGBl. 2026 I Nr. 364`), proving that the § 5f inspection offence lost its €50,000 express cap (dropping 50× to €1,000 under § 17 OWiG) while `Nr. 3f` literally matches both €10M/€7M and €50,000 before *lex specialis*.

---

## 2. Live drafting defects verified in German federal law (23 entries / 26+ individual faults)

Every defect below was independently audited against official `gesetze-im-internet.de` XML snapshots (10 Dec 2026) and official *Bundesgesetzblatt* (`recht.bund.de`) PDFs by our multi-model Audit Council (**Astra 6.3 High** + **Fable 5.2 High**). Full evidence, BGBl citations, direct statute links, and rejected false positives are documented in **[reports/german_federal_law_confirmed_faults.md](reports/german_federal_law_confirmed_faults.md)**.

### Headline `HIGH`-Severity Live Fine & Sanction Defects
- **EnWG § 95 Abs. 2 Nr. 6, Abs. 3, Abs. 4, Abs. 11** (`BGBl. 2026 I Nr. 364`, in force 03.12.2026): Missed `3f → 3g` renumbering causes a 50× fine-cap drop on § 5f inspections (`€50,000 → €1,000`), excludes `Nr. 3f` from turnover fines (`Abs. 3/4`), and misassigns BSI authority (`Abs. 11`).
- **EnWG § 95 Abs. 1 Nr. 4b, 4c & § 91 Abs. 1 Nr. 4** (`BGBl. 2025 I Nr. 283`): Missed `§ 35h → § 35j` renumbering leaves €100,000 gas-storage fines citing non-existent `§ 35h Abs. 7 S. 1` and wrong `§ 35h Abs. 2 S. 1`.
- **BMG § 54 Abs. 2 Nr. 5** (`BGBl. 2026 I Nr. 199`, in force 10.07.2026): Cites non-existent `§ 28 Abs. 4` (moved to `Abs. 3`); €1,000 shipowner fine un-enforceable under Art. 103 Abs. 2 GG.
- **TierSchNutztV § 44 Abs. 1 Nr. 44b**: Missing letter `a` (`§ 35 Abs. 7` instead of `§ 35a Abs. 7`; § 35 ends at Abs. 5).
- **AWaffV § 34 Nr. 11**: Active fine citing repealed `§ 12 Abs. 2 S. 2 AWaffV` (real sanction gap since 01.09.2020; `§ 58 Abs. 23 WaffG` only saves Abs. 4–6; also verified in [AWaffVGenerated.lean](lean/GermanLaw/NormGraph/AWaffVGenerated.lean)).

### 2026 Financial Market Cascades (`StoFöG` & `BRUBEG`) + Cross-Statute & Semantic Faults
- **Standortfördergesetz (`BGBl. 2026 I Nr. 33`, 04.02.2026) — 4 confirmed faults:** `WpPG § 18a Abs. 5 → § 22 Abs. 4` (now Abs. 3), `BörsG § 50 Abs. 2 Nr. 22 & § 50a Abs. 2 → repealed § 26e`, `WpHG § 120 Abs. 8 Nr. 122 → repealed § 82 Abs. 11 & § 26e BörsG`, `BAFinBefugV § 1 Nr. 1 → repealed § 102 WpHG`.
- **BRUBEG (`BGBl. 2026 I Nr. 81`, 31.03.2026) — 2 confirmed faults:** `FinStabDEV § 2 Abs. 2 Nr. 31` & `WoImmoDarlRV § 3 Abs. 3` both define current mortgage lending value via repealed `§ 22 SolvV`.
- **Additional confirmed faults (see full table in [reports/german_federal_law_confirmed_faults.md](reports/german_federal_law_confirmed_faults.md)):** `WpIG § 78 Abs. 2 S. 3 → repealed § 128 AktG`, `FPfZG § 12 Abs. 1 Nr. 3` omitted from `Abs. 3` fine caps since 2015, `KAGB §§ 299, 295b, 306a`, `VermAnlG § 24 Abs. 6 S. 3`, `AVBFernwärmeV § 34 Abs. 1 → HGB § 4` (28 years dead since HRefG 1998), `DMBilG § 48 → HGB § 319a`, `AO § 67 → BPflV § 10`, `BMG § 3 → StAG § 29`, `SchSiHafV § 42 & § 1`, `EnergieStV § 111 Abs. 1 Nr. 17`.

---

## Reproduce

```bash
# Build all Lean 4 proofs (45 jobs), AxiomCheck gate, and evaluation binary
cd lean && lake build

# Run Z3 SMT audit + compiled Lean binary differential oracle (1,700 cases)
cd .. && .venv/bin/python scripts/z3_audit_and_benchmark.py
```
