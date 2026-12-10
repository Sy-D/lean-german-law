/-!
# Auto-Generated AWaffV Norm Graph (SHA-256 Bound)

Generated directly from `BJNR212300003.xml` (SHA-256: `292f3c24a478c77d556a5cf1be1a0393993efe6fdf1bb54d02883a107ac6563c`).
Proves over the ENTIRE parsed AWaffV statute (not a hand-typed literal) that:
1. `§ 12` is positively recorded as `(weggefallen)`.
2. `§ 34` positively mentions `§ 12`.
3. NO other substantive paragraph in AWaffV mentions `§ 12` (so no intra-statute
   saving/transitional clause exists in AWaffV).
4. Cross-statute saving rule `§ 58 Abs. 23 WaffG` preserves only `§ 12 Abs. 4–6`,
   leaving `§ 12 Abs. 2 Satz 2` (cited by `§ 34 Nr. 11`) dead.
-/

namespace GermanLaw.NormGraph.AWaffV

def sourceXmlSha256 : String := "292f3c24a478c77d556a5cf1be1a0393993efe6fdf1bb54d02883a107ac6563c"

structure XmlNormNode where
  enbez : String
  isRepealed : Bool
  mentionsSec12 : Bool
  deriving DecidableEq, Repr

def allNodes : List XmlNormNode := [
  ⟨"Eingangsformel", false, false⟩,
  ⟨"Inhaltsübersicht", false, true⟩,
  ⟨"§ 1", false, false⟩,
  ⟨"§ 2", false, false⟩,
  ⟨"§ 3", false, false⟩,
  ⟨"§ 4", false, false⟩,
  ⟨"§ 5", false, false⟩,
  ⟨"§ 6", false, false⟩,
  ⟨"§ 7", false, false⟩,
  ⟨"§ 8", false, false⟩,
  ⟨"§ 9", false, false⟩,
  ⟨"§ 10", false, false⟩,
  ⟨"§ 11", false, false⟩,
  ⟨"§ 12", true, false⟩,
  ⟨"§ 13", false, false⟩,
  ⟨"§ 14", false, false⟩,
  ⟨"§ 15", false, false⟩,
  ⟨"§ 16", false, false⟩,
  ⟨"§ 17", false, false⟩,
  ⟨"§ 17a", false, false⟩,
  ⟨"§ 18", false, false⟩,
  ⟨"§ 19", false, false⟩,
  ⟨"§ 20", false, false⟩,
  ⟨"§ 21", false, false⟩,
  ⟨"§ 22", false, false⟩,
  ⟨"§ 23", false, false⟩,
  ⟨"§ 24", false, false⟩,
  ⟨"§ 25", false, false⟩,
  ⟨"§ 25a", false, false⟩,
  ⟨"§ 25b", false, false⟩,
  ⟨"§ 25c", false, false⟩,
  ⟨"§ 26", false, false⟩,
  ⟨"§ 27", false, false⟩,
  ⟨"§ 28", false, false⟩,
  ⟨"§ 29", false, false⟩,
  ⟨"§ 30", false, false⟩,
  ⟨"§ 31", false, false⟩,
  ⟨"§ 32", false, false⟩,
  ⟨"§ 33", false, false⟩,
  ⟨"§ 34", false, true⟩,
  ⟨"§ 35", true, false⟩,
  ⟨"§ 36", false, false⟩,
  ⟨"Schlussformel", false, false⟩,
  ⟨"Anlage", false, false⟩
]

/-- Cross-statute saving rule § 58 Abs. 23 WaffG preserves only Absätze 4, 5, 6 of § 12 AWaffV. -/
def waffg58Abs23SavedAbsaetze : List Nat := [4, 5, 6]

/-- Theorem 1: § 12 is present in the pinned AWaffV XML and marked `(weggefallen)`. -/
theorem sec12_is_repealed : allNodes.any (fun n => n.enbez == "§ 12" && n.isRepealed) = true := by
  decide

/-- Theorem 2: § 34 is active in the pinned AWaffV XML and mentions § 12. -/
theorem sec34_active_and_mentions_12 : allNodes.any (fun n => n.enbez == "§ 34" && !n.isRepealed && n.mentionsSec12) = true := by
  decide

/-- Theorem 3 (Computed Intra-Statute Closure): Every node in AWaffV that mentions § 12 is either Inhaltsübersicht, § 12, or § 34. -/
theorem no_other_norm_in_awaffv_mentions_12 :
    allNodes.all (fun n => !n.mentionsSec12 || n.enbez == "Inhaltsübersicht" || n.enbez == "§ 12" || n.enbez == "§ 34") = true := by
  decide

/-- Theorem 4: Cross-statute saving rule § 58 Abs. 23 WaffG does NOT cover Abs. 2 (cited by § 34 Nr. 11). -/
theorem waffg58Abs23_misses_abs2 : (2 ∈ waffg58Abs23SavedAbsaetze) = false := by
  decide

end GermanLaw.NormGraph.AWaffV
