/-!
# EnWG § 95 Abs. 1–2 Cross-Amendment Fine-Cap Preservation Proof (March 2026 vs. Nov 2026)

Models the **same substantive offences** across the renumbering in
BGBl. 2026 I Nr. 364 (Art. 5 Nr. 3, 30 Nov 2026) vs. the prior March 2026 version:
- Substantive offence `sec5fInspection` (§ 5f Abs. 5 S. 1): numbered `3f` (March 2026) -> `3g` (Nov 2026).
- Substantive offence `sec5dReporting` (§ 5d Abs. 3 S. 1): numbered `3f` (Nov 2026).

Proves two concrete, non-vacuous witnesses (with *lex specialis* kept explicit, never hidden):
1. **Lost Express Fine Cap (`sec5fInspection`):** Had an express 50,000 EUR tier in March 2026 (`Abs. 2 Nr. 6`),
   drops to **zero** express tiers in Nov 2026 (falling back to § 17 Abs. 1 OWiG = 1,000 EUR intent / 500 EUR negligence).
2. **Literal Dual-Tier Overlap (`sec5dReporting` for a BSIG critical entity):** Matches BOTH the
   10,000,000 EUR tier (`Abs. 2 Nr. 1a`) AND the 50,000 EUR tier (`Abs. 2 Nr. 6`) in Nov 2026
   before applying any interpretive *lex specialis* priority rule.
-/

namespace GermanLaw.EnWG

/-- Substantive conduct offences (invariant across statutory renumbering). -/
inductive SubstantiveOffence where
  | sec5dReporting   -- § 5d Abs. 3 S. 1 (IT-security reporting duty)
  | sec5fInspection  -- § 5f Abs. 5 S. 1 (inspection / access / info duty)
  deriving DecidableEq, Repr

/-- Entity classification under § 28 BSIG relevant to § 95 Abs. 2 Nr. 1 EnWG. -/
inductive BsigClass where
  | besondersWichtig  -- § 28 Abs. 1 S. 1 BSIG (10,000,000 EUR)
  | wichtig           -- § 28 Abs. 2 S. 1 BSIG (7,000,000 EUR)
  | sonstige          -- non-BSIG network operator
  deriving DecidableEq, Repr

/-- Printed paragraph labels in § 95 Abs. 1 EnWG. -/
inductive OffenceLabel where
  | nr3f
  | nr3g
  deriving DecidableEq, Repr

/-- Statutory version: March 2026 vs. November 30, 2026 (BGBl. 2026 I Nr. 364). -/
inductive EnwgVersion where
  | march2026
  | nov2026
  deriving DecidableEq, Repr

/-- Mapping from substantive offence to its printed § 95 Abs. 1 label in each version. -/
def labelOf (ver : EnwgVersion) (off : SubstantiveOffence) : Option OffenceLabel :=
  match ver, off with
  | .march2026, .sec5fInspection => some .nr3f
  | .march2026, .sec5dReporting  => none         -- inserted/renumbered into 3f in Nov 2026
  | .nov2026,   .sec5dReporting  => some .nr3f
  | .nov2026,   .sec5fInspection => some .nr3g   -- moved from 3f -> 3g by BGBl. 2026 I Nr. 364

/--
All express § 95 Abs. 2 fine caps (in Euro) whose literal wording matches `(label, bsigClass)`.
Returns a list so overlapping tiers are made explicit rather than silently resolved.
-/
def literalExpressCapsEuro (ver : EnwgVersion) (lbl : OffenceLabel) (cls : BsigClass) : List Nat :=
  match ver with
  | .march2026 =>
    -- In March 2026, Abs. 2 Nr. 6 assigned 50,000 EUR to 3f (§ 5f inspection).
    match lbl with
    | .nr3f => [50000]
    | .nr3g => []
  | .nov2026 =>
    -- In Nov 2026 (pinned XML):
    -- Abs. 2 Nr. 1 covers "3b, 3d bis 3f": 10M (besonders wichtig) / 7M (wichtig)
    -- Abs. 2 Nr. 6 STILL lists "2, 3f und 5 Buchstabe e": 50,000 EUR (unconditionally!)
    -- 3g appears NOWHERE in Abs. 2.
    let tier1 :=
      if lbl == .nr3f then
        match cls with
        | .besondersWichtig => [10000000]
        | .wichtig          => [7000000]
        | .sonstige         => []
      else []
    let tier6 := if lbl == .nr3f then [50000] else []
    tier1 ++ tier6

/-- Express caps matching a substantive offence in a given statutory version. -/
def expressCapsForOffence (ver : EnwgVersion) (off : SubstantiveOffence) (cls : BsigClass) : List Nat :=
  match labelOf ver off with
  | none     => []
  | some lbl => literalExpressCapsEuro ver lbl cls

/-- Effective statutory cap for intentional conduct using § 17 Abs. 1 OWiG (1,000 EUR) when no express Abs. 2 tier matches. -/
def effectiveCapsIntentEuro (ver : EnwgVersion) (off : SubstantiveOffence) (cls : BsigClass) : List Nat :=
  match expressCapsForOffence ver off cls with
  | [] => [1000]  -- § 17 Abs. 1 OWiG fallback (Art. 103 Abs. 2 GG / § 3 OWiG bars analogy to old 3f)
  | xs => xs

/--
**Theorem 1 (Broken Cap-Preservation for § 5f Inspection Offence):**
Moving the § 5f inspection offence from `3f` to `3g` without updating `Abs. 2 Nr. 6`
dropped its express fine cap from `[50000]` (March 2026) to `[]` (Nov 2026),
reducing the statutory intent maximum 50× to `1000` EUR (§ 17 Abs. 1 OWiG).
-/
theorem sec5f_inspection_lost_express_cap (cls : BsigClass) :
    expressCapsForOffence .march2026 .sec5fInspection cls = [50000] ∧
    expressCapsForOffence .nov2026   .sec5fInspection cls = [] ∧
    effectiveCapsIntentEuro .nov2026 .sec5fInspection cls = [1000] := by
  cases cls <;> decide

/--
**Theorem 2 (Literal Dual-Tier Overlap for § 5d Reporting Offence):**
Under the Nov 2026 wording (before any interpretive *lex specialis* rule),
a `besondersWichtig` BSIG entity violating § 5d Abs. 3 S. 1 (`Nr. 3f`) literally matches
TWO distinct fine caps simultaneously: `10,000,000` EUR (`Abs. 2 Nr. 1a`) and `50,000` EUR (`Abs. 2 Nr. 6`).
-/
theorem sec5d_reporting_bsig_dual_tier_overlap :
    expressCapsForOffence .nov2026 .sec5dReporting .besondersWichtig = [10000000, 50000] ∧
    expressCapsForOffence .nov2026 .sec5dReporting .wichtig          = [7000000, 50000] := by
  decide

end GermanLaw.EnWG
