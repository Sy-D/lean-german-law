/-
  Auto-generated from pinned official XML:
    data/snapshots/famgkg/BJNR266600008.xml
    SHA-256: 2e8974b9acf3e4e385f40006eedf66e534651a482eab424d85894f6d456c9cd3
    Fundstelle Anlage 2: BGBl. 2025 I Nr. 109, S. 14

  Completes the German Court & Notary Fee Quartet (GKG, RVG, GNotKG, FamGKG):
  proves universal cent-level equivalence between FamGKG § 28 Abs. 1 and all
  42 statutory rows of Anlage 2 across every cent from €0.01 to €500,000.00
  (50,000,000 cents), plus unbounded cross-statute equivalence FamGKG § 28 = GKG § 34.
-/

import GermanLaw.GKG.Section34AndAnlage2

namespace GermanLaw.FamGKG

def sourceXmlSha256 : String := "2e8974b9acf3e4e385f40006eedf66e534651a482eab424d85894f6d456c9cd3"

/-- Ceiling division `⌈n / d⌉` for positive `d`, matching "für jeden angefangenen Betrag". -/
def ceilDiv (n d : Nat) : Nat :=
  (n + d - 1) / d

/-- FamGKG § 28 Abs. 1 (all values and fees in Euro-cents). -/
def feeCent (v : Nat) : Nat :=
  if v ≤ 50000 then 4000
  else if v ≤ 200000 then
    4000 + ceilDiv (v - 50000) 50000 * 2100
  else if v ≤ 1000000 then
    10300 + ceilDiv (v - 200000) 100000 * 2250
  else if v ≤ 2500000 then
    28300 + ceilDiv (v - 1000000) 300000 * 3050
  else if v ≤ 5000000 then
    43550 + ceilDiv (v - 2500000) 500000 * 4050
  else if v ≤ 20000000 then
    63800 + ceilDiv (v - 5000000) 1500000 * 14000
  else if v ≤ 50000000 then
    203800 + ceilDiv (v - 20000000) 3000000 * 21000
  else
    413800 + ceilDiv (v - 50000000) 5000000 * 21000

/-- All 42 statutory rows of FamGKG Anlage 2 (BGBl. 2025 I Nr. 109, S. 14). -/
def anlage2 : List (Nat × Nat) := [
  (50000, 4000),
  (100000, 6100),
  (150000, 8200),
  (200000, 10300),
  (300000, 12550),
  (400000, 14800),
  (500000, 17050),
  (600000, 19300),
  (700000, 21550),
  (800000, 23800),
  (900000, 26050),
  (1000000, 28300),
  (1300000, 31350),
  (1600000, 34400),
  (1900000, 37450),
  (2200000, 40500),
  (2500000, 43550),
  (3000000, 47600),
  (3500000, 51650),
  (4000000, 55700),
  (4500000, 59750),
  (5000000, 63800),
  (6500000, 77800),
  (8000000, 91800),
  (9500000, 105800),
  (11000000, 119800),
  (12500000, 133800),
  (14000000, 147800),
  (15500000, 161800),
  (17000000, 175800),
  (18500000, 189800),
  (20000000, 203800),
  (23000000, 224800),
  (26000000, 245800),
  (29000000, 266800),
  (32000000, 287800),
  (35000000, 308800),
  (38000000, 329800),
  (41000000, 350800),
  (44000000, 371800),
  (47000000, 392800),
  (50000000, 413800)
]

def lookup (v : Nat) : List (Nat × Nat) → Option Nat
  | [] => none
  | (limit, fee) :: rest => if v ≤ limit then some fee else lookup v rest

/-- **Cross-Statute Equivalence Theorem:** FamGKG § 28 Abs. 1 is mathematically
    identical to GKG § 34 Abs. 1 for ALL `v : Nat` (unbounded). -/
theorem famgkg_eq_gkg_fee (v : Nat) :
    feeCent v = GermanLaw.GKG.gebuehrParagraph34Cent v := by
  have hsplit :
      v ≤ 50000 ∨ (50000 < v ∧ v ≤ 200000) ∨ (200000 < v ∧ v ≤ 1000000) ∨
      (1000000 < v ∧ v ≤ 2500000) ∨ (2500000 < v ∧ v ≤ 5000000) ∨
      (5000000 < v ∧ v ≤ 20000000) ∨ (20000000 < v ∧ v ≤ 50000000) ∨
      50000000 < v := by omega
  unfold feeCent GermanLaw.GKG.gebuehrParagraph34Cent ceilDiv GermanLaw.GKG.ceilDiv
  rcases hsplit with h | ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩ | h
  · simp only [h, ↓reduceIte]
  · simp only [show ¬ v ≤ 50000 by omega, h2, show (v - 50000 == 0) = false by simp; omega, Bool.false_eq_true, ↓reduceIte]
  · simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, h2, show (v - 200000 == 0) = false by simp; omega, Bool.false_eq_true, ↓reduceIte]
  · simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, h2, show (v - 1000000 == 0) = false by simp; omega, Bool.false_eq_true, ↓reduceIte]
  · simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, h2, show (v - 2500000 == 0) = false by simp; omega, Bool.false_eq_true, ↓reduceIte]
  · simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, h2, show (v - 5000000 == 0) = false by simp; omega, Bool.false_eq_true, ↓reduceIte]
  · simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, show ¬ v ≤ 20000000 by omega, h2, show (v - 20000000 == 0) = false by simp; omega, Bool.false_eq_true, ↓reduceIte]
  · simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, show ¬ v ≤ 20000000 by omega, show ¬ v ≤ 50000000 by omega, show (v - 50000000 == 0) = false by simp; omega, Bool.false_eq_true, ↓reduceIte]

theorem feeCent_mono {x y : Nat} (h : x ≤ y) : feeCent x ≤ feeCent y := by
  rw [famgkg_eq_gkg_fee x, famgkg_eq_gkg_fee y]
  exact GermanLaw.GKG.gebuehrParagraph34Cent_mono h

private def rowsAgree (prev : Nat) : List (Nat × Nat) → Bool
  | [] => true
  | (limit, fee) :: rest =>
    prev < limit && feeCent (prev + 1) == fee && feeCent limit == fee && rowsAgree limit rest

private theorem lookup_eq_of_agree (prev v : Nat) (rows : List (Nat × Nat))
    (hprev : prev < v) (hagree : rowsAgree prev rows = true) :
    ∀ fee, lookup v rows = some fee → feeCent v = fee := by
  induction rows generalizing prev with
  | nil => intro fee h; simp [lookup] at h
  | cons hd tl ih =>
    rcases hd with ⟨limit, rowFee⟩
    simp only [rowsAgree, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hagree
    rcases hagree with ⟨⟨⟨hord, hlo⟩, hhi⟩, hrest⟩
    intro fee hlk
    simp only [lookup] at hlk
    by_cases hv : v ≤ limit
    · simp only [hv, ↓reduceIte, Option.some.injEq] at hlk
      subst hlk
      have m1 : feeCent (prev + 1) ≤ feeCent v := feeCent_mono (by omega)
      have m2 : feeCent v ≤ feeCent limit := feeCent_mono hv
      omega
    · simp only [hv, ↓reduceIte] at hlk
      exact ih limit (by omega) hrest fee hlk

private theorem lookup_isSome_of_le_last (v : Nat) (rows : List (Nat × Nat))
    (hex : ∃ r ∈ rows, v ≤ r.1) :
    ∃ fee, lookup v rows = some fee := by
  induction rows with
  | nil => rcases hex with ⟨_, hmem, _⟩; cases hmem
  | cons hd tl ih =>
    rcases hd with ⟨limit, rowFee⟩
    simp only [lookup]
    by_cases hv : v ≤ limit
    · exact ⟨rowFee, by simp [hv]⟩
    · simp only [hv, ↓reduceIte]
      apply ih
      rcases hex with ⟨r, hmem, hr⟩
      cases hmem with
      | head => omega
      | tail _ htl => exact ⟨r, htl, hr⟩

private theorem anlage2_has_50m : (50000000, 413800) ∈ anlage2 := by
  decide

/-- **Main Theorem (unconditional):** For EVERY cent `v` from €0.01 to €500,000.00
    (50,000,000 distinct values), `lookup v anlage2 = some (feeCent v)`. -/
theorem famgkg_sec28_eq_anlage2_all_50m_cents (v : Nat) (hv1 : 0 < v) (hv2 : v ≤ 50000000) :
    lookup v anlage2 = some (feeCent v) := by
  obtain ⟨fee, hlk⟩ := lookup_isSome_of_le_last v anlage2 ⟨(50000000, 413800), anlage2_has_50m, hv2⟩
  have heq := lookup_eq_of_agree 0 v anlage2 hv1 (by decide) fee hlk
  rw [heq]; exact hlk

end GermanLaw.FamGKG
