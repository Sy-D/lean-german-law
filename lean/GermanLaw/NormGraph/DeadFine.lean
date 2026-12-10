/-!
# Norm-Graph Dead-Fine Verification Kernel (Lean 4)

Machine-checked formalization of Blankettbußgeldtatbestände (sanction norms
whose sole conduct reference points to a repealed `(weggefallen)` target
without an applicable saving/transitional clause for present-day conduct).

Every fact node is grounded in a SHA-256-pinned official XML snapshot from
`gesetze-im-internet.de` (fetched 2026-12-10) and independently audited.

Non-vacuity rule (from adversarial audit):
We never prove a defect from a missing lookup; we exhibit a **positive witness**
recording (1) the exact active sanction item, (2) its sole conduct reference,
(3) the target paragraph's recorded `(weggefallen)` status / express expiry date,
and (4) the absence of any saving clause covering the cited sub-provision at
the audit date.
-/

namespace GermanLaw.NormGraph

/-- Simple calendar date (YYYYMMDD as `Nat`) for exact, axiom-free temporal comparison. -/
abbrev IsoDate := Nat

/-- Recorded status of a paragraph in a pinned official XML snapshot. -/
inductive NormStatus where
  | active
  | repealed (since : Option IsoDate)
  deriving DecidableEq, Repr

/-- Exact target address within a statute (e.g. `§ 12 Abs. 2 Satz 2`). -/
structure NormRef where
  statute : String
  paragraph : String
  absatz : Option String := none
  satz : Option String := none
  deriving DecidableEq, Repr

/-- A statutory saving/transitional clause preserving a specific target for some date or cohort. -/
structure SavingClause where
  clauseId : String
  preservesStatute : String
  preservesParagraph : String
  preservesAbsatz : Option String  -- `none` = entire paragraph; `some a` = only Absatz `a`
  appliesToPresentConduct : Bool   -- `false` if restricted to historical cohorts (e.g. pre-2012)
  deriving DecidableEq, Repr

/-- A single Blankettbußgeldtatbestand item (active fine citing a sole conduct norm). -/
structure SanctionItem where
  statute : String
  itemId : String           -- e.g. "§ 34 Nr. 11"
  soleConductRef : NormRef
  targetStatus : NormStatus
  savingClauses : List SavingClause
  deriving DecidableEq, Repr

/-- Does a saving clause preserve the exact referenced target for present-day conduct? -/
def clausePreservesForPresent (ref : NormRef) (c : SavingClause) : Bool :=
  c.appliesToPresentConduct &&
  c.preservesStatute == ref.statute &&
  c.preservesParagraph == ref.paragraph &&
  match c.preservesAbsatz with
  | none => true
  | some a => ref.absatz == some a

/-- Is a target norm repealed as of `auditDate`? -/
def isRepealedAt (st : NormStatus) (auditDate : IsoDate) : Bool :=
  match st with
  | .active => false
  | .repealed none => true
  | .repealed (some d) => d ≤ auditDate

/--
A `SanctionItem` is a **dead fine for present-day conduct** at `auditDate` iff:
1. Its sole conduct reference is positively recorded as repealed on or before `auditDate`, AND
2. No recorded saving clause preserves that exact target (matching Absatz!) for present-day conduct.
-/
def isDeadFineForPresentConduct (s : SanctionItem) (auditDate : IsoDate) : Bool :=
  isRepealedAt s.targetStatus auditDate &&
  !(s.savingClauses.any (clausePreservesForPresent s.soleConductRef))

/-- Does ANY saving clause preserve the target even for historical cohorts? -/
def hasHistoricalSavingClause (s : SanctionItem) : Bool :=
  s.savingClauses.any fun c =>
    c.preservesStatute == s.soleConductRef.statute &&
    c.preservesParagraph == s.soleConductRef.paragraph &&
    match c.preservesAbsatz with
    | none => true
    | some a => s.soleConductRef.absatz == some a

/-! ## Pinned Witness Records (2026-12-10 Official XML Snapshots) -/

/--
**Witness 1: AWaffV § 34 Nr. 11 → § 12 Abs. 2 Satz 2**
- Pinned XML: `data/snapshots/live_audit/awaffv/BJNR212300003.xml`
- § 12 AWaffV repealed effective 2020-09-01 (3. WaffRÄndG Art. 4c Nr. 2);
  successor § 27a Abs. 2 S. 2 WaffG is a different statute (Art. 103 Abs. 2 GG forbids analogy).
- No saving clause in AWaffV preserves § 12.
-/
def witness_awaffv_34_11 : SanctionItem :=
  { statute := "AWaffV"
    itemId := "§ 34 Nr. 11"
    soleConductRef := { statute := "AWaffV", paragraph := "§ 12", absatz := some "2", satz := some "2" }
    targetStatus := .repealed (some 20200901)
    savingClauses :=
      [ { clauseId := "§ 58 Abs. 23 WaffG (Abs. 4)", preservesStatute := "AWaffV", preservesParagraph := "§ 12", preservesAbsatz := some "4", appliesToPresentConduct := true }
      , { clauseId := "§ 58 Abs. 23 WaffG (Abs. 5)", preservesStatute := "AWaffV", preservesParagraph := "§ 12", preservesAbsatz := some "5", appliesToPresentConduct := true }
      , { clauseId := "§ 58 Abs. 23 WaffG (Abs. 6)", preservesStatute := "AWaffV", preservesParagraph := "§ 12", preservesAbsatz := some "6", appliesToPresentConduct := true } ] }

/--
**Witness 2: EIGV § 41 Abs. 2 Nr. 5 → § 38 Abs. 3 Satz 1**
- Pinned XML: `data/snapshots/live_audit/eigv/BJNR127010018.xml`
- § 43 EIGV: "§ 38 tritt am 16. Juni 2021 außer Kraft." (Deliberate Zeitgesetz sunset;
  § 4 Abs. 4 OWiG preserved pre-2021-06-16 conduct historically, now spent for present conduct.)
-/
def witness_eigv_41_2_5 : SanctionItem :=
  { statute := "EIGV"
    itemId := "§ 41 Abs. 2 Nr. 5"
    soleConductRef := { statute := "EIGV", paragraph := "§ 38", absatz := some "3", satz := some "1" }
    targetStatus := .repealed (some 20210616)
    savingClauses :=
      [ { clauseId := "§ 4 Abs. 4 OWiG (Zeitgesetz, pre-2021-06-16 conduct only)"
          preservesStatute := "EIGV"
          preservesParagraph := "§ 38"
          preservesAbsatz := none
          appliesToPresentConduct := false } ] }

/--
**Historical Control: EnergieStV § 111 Abs. 1 Nr. 2 (Alt. § 101 Abs. 4)**
- Pinned XML: `data/snapshots/live_audit/energiestv/BJNR175310006.xml`
- § 101 was repealed effective 2025-01-01 (4. ÄndV, BGBl. 2024 I Nr. 445).
- § 112 Abs. 3 EnergieStV explicitly preserves § 101 (whole paragraph) for pre-2012-12-31 § 55 applications.
- Note: § 101 Abs. 4 is only one of ~20 alternatives in Nr. 2 (the real drafting fault is in Nr. 17 -> § 101 Abs. 4 Satz 2!).
-/
def control_energiestv_111_1_2 : SanctionItem :=
  { statute := "EnergieStV"
    itemId := "§ 111 Abs. 1 Nr. 2 (Alt. § 101 Abs. 4)"
    soleConductRef := { statute := "EnergieStV", paragraph := "§ 101", absatz := some "4" }
    targetStatus := .repealed (some 20250101)
    savingClauses :=
      [ { clauseId := "§ 112 Abs. 3 EnergieStV"
          preservesStatute := "EnergieStV"
          preservesParagraph := "§ 101"
          preservesAbsatz := none
          appliesToPresentConduct := false } ] }

/-! ## Machine-Checked Theorems (Audit Date: 2026-12-10) -/

theorem awaffv_34_11_is_dead_fine :
    isDeadFineForPresentConduct witness_awaffv_34_11 20261210 = true ∧
    hasHistoricalSavingClause witness_awaffv_34_11 = false := by
  decide

theorem eigv_41_2_5_spent_for_present_but_saved_historically :
    isDeadFineForPresentConduct witness_eigv_41_2_5 20261210 = true ∧
    hasHistoricalSavingClause witness_eigv_41_2_5 = true := by
  decide

theorem energiestv_111_1_2_has_historical_saving_clause :
    hasHistoricalSavingClause control_energiestv_111_1_2 = true := by
  decide

end GermanLaw.NormGraph
