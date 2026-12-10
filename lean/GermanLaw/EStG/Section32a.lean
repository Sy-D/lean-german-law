/-!
# EStG § 32a (Veranlagungszeitraum 2026)

Exact integer formalization of the German Income Tax Tariff
(§ 32a Abs. 1 & Abs. 5 EStG, ab VZ 2026).
Pinned snapshot: `gesetze-im-internet.de/estg/xml.zip` (2026-12-09).

All formulas are scaled to exact integer arithmetic before applying the
statutory floor rounding (`Abs. 1 Satz 6`: "auf den nächsten vollen Euro-Betrag abzurunden").
Zero floating-point, zero `Real`, zero `sorry`, zero custom `axiom`.
-/

namespace GermanLaw.EStG

/--
§ 32a Abs. 1 EStG (VZ 2026): Tarifliche Einkommensteuer in vollen Euro
für das auf volle Euro abgerundete zu versteuernde Einkommen `x : Nat`.
-/
def est2026 (x : Nat) : Nat :=
  if x ≤ 12348 then
    0
  else if x ≤ 17799 then
    let dy := x - 12348
    ((91451 * dy + 1400000000) * dy) / 10000000000
  else if x ≤ 69878 then
    let dz := x - 17799
    ((17310 * dz + 2397000000) * dz + 10348700000000) / 10000000000
  else if x ≤ 277825 then
    (42 * x - 1113563) / 100
  else
    (45 * x - 1947038) / 100

/-- § 32a Abs. 5 EStG (VZ 2026): Splitting-Verfahren für zusammenveranlagte Ehegatten. -/
def splitting2026 (gemeinsamesEinkommen : Nat) : Nat :=
  2 * est2026 (gemeinsamesEinkommen / 2)

/-- Exact statutory boundary continuity checks at all 4 tariff zone transitions (VZ 2026). -/
theorem est2026_zone_boundaries :
    est2026 12348 = 0 ∧
    est2026 12349 = 0 ∧
    est2026 17799 = 1034 ∧
    est2026 17800 = 1035 ∧
    est2026 69878 = 18213 ∧
    est2026 69879 = 18213 ∧
    est2026 277825 = 105550 ∧
    est2026 277826 = 105551 := by
  unfold est2026; simp

/-- Splitting identity for even combined incomes. -/
theorem splitting2026_even (x : Nat) : splitting2026 (2 * x) = 2 * est2026 x := by
  unfold splitting2026
  have h : 2 * x / 2 = x := by omega
  rw [h]

private theorem poly_step_le0 (a b d : Nat) :
    (a * d + b) * d ≤ (a * (d + 1) + b) * (d + 1) := by
  have h1 : a * d ≤ a * (d + 1) := Nat.mul_le_mul_left a (Nat.le_succ d)
  have h2 : a * d + b ≤ a * (d + 1) + b := Nat.add_le_add_right h1 b
  exact Nat.mul_le_mul h2 (Nat.le_succ d)

private theorem poly_step_le (a b k d : Nat) :
    ((a * d + b) * d + k) ≤ ((a * (d + 1) + b) * (d + 1) + k) :=
  Nat.add_le_add_right (poly_step_le0 a b d) k

private theorem split_est2026 (x : Nat) :
    x < 12348 ∨ x = 12348 ∨
    (12348 < x ∧ x < 17799) ∨ x = 17799 ∨
    (17799 < x ∧ x < 69878) ∨ x = 69878 ∨
    (69878 < x ∧ x < 277825) ∨ x = 277825 ∨
    277825 < x := by
  omega

/-- Single-step monotonicity: increasing taxable income by 1 EUR never decreases income tax. -/
theorem est2026_step_mono (x : Nat) : est2026 x ≤ est2026 (x + 1) := by
  rcases split_est2026 x with
    h | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | h
  · unfold est2026; simp only [show x ≤ 12348 by omega, show x + 1 ≤ 12348 by omega, ↓reduceIte]; omega
  · subst h; have hzb := est2026_zone_boundaries; rw [hzb.1, show (12348 : Nat) + 1 = 12349 by omega, hzb.2.1]; omega
  · unfold est2026
    simp only [show ¬ x ≤ 12348 by omega, show x ≤ 17799 by omega,
               show ¬ x + 1 ≤ 12348 by omega, show x + 1 ≤ 17799 by omega, ↓reduceIte]
    rw [show x + 1 - 12348 = (x - 12348) + 1 by omega]
    apply Nat.div_le_div_right
    exact poly_step_le0 91451 1400000000 (x - 12348)
  · subst h; have hzb := est2026_zone_boundaries; rw [hzb.2.2.1, show (17799 : Nat) + 1 = 17800 by omega, hzb.2.2.2.1]; omega
  · unfold est2026
    simp only [show ¬ x ≤ 12348 by omega, show ¬ x ≤ 17799 by omega, show x ≤ 69878 by omega,
               show ¬ x + 1 ≤ 12348 by omega, show ¬ x + 1 ≤ 17799 by omega, show x + 1 ≤ 69878 by omega, ↓reduceIte]
    rw [show x + 1 - 17799 = (x - 17799) + 1 by omega]
    apply Nat.div_le_div_right
    exact poly_step_le 17310 2397000000 10348700000000 (x - 17799)
  · subst h; have hzb := est2026_zone_boundaries; rw [hzb.2.2.2.2.1, show (69878 : Nat) + 1 = 69879 by omega, hzb.2.2.2.2.2.1]; omega
  · unfold est2026
    simp only [show ¬ x ≤ 12348 by omega, show ¬ x ≤ 17799 by omega, show ¬ x ≤ 69878 by omega, show x ≤ 277825 by omega,
               show ¬ x + 1 ≤ 12348 by omega, show ¬ x + 1 ≤ 17799 by omega, show ¬ x + 1 ≤ 69878 by omega, show x + 1 ≤ 277825 by omega, ↓reduceIte]
    exact Nat.div_le_div_right (Nat.sub_le_sub_right (Nat.mul_le_mul_left 42 (Nat.le_succ x)) 1113563)
  · subst h; have hzb := est2026_zone_boundaries; rw [hzb.2.2.2.2.2.2.1, show (277825 : Nat) + 1 = 277826 by omega, hzb.2.2.2.2.2.2.2]; omega
  · unfold est2026
    simp only [show ¬ x ≤ 12348 by omega, show ¬ x ≤ 17799 by omega, show ¬ x ≤ 69878 by omega, show ¬ x ≤ 277825 by omega,
               show ¬ x + 1 ≤ 12348 by omega, show ¬ x + 1 ≤ 17799 by omega, show ¬ x + 1 ≤ 69878 by omega, show ¬ x + 1 ≤ 277825 by omega, ↓reduceIte]
    exact Nat.div_le_div_right (Nat.sub_le_sub_right (Nat.mul_le_mul_left 45 (Nat.le_succ x)) 1947038)

/-- Universal monotonicity of § 32a Abs. 1 EStG (VZ 2026) over all incomes `x ≤ y`. -/
theorem est2026_monotone (x y : Nat) (h : x ≤ y) : est2026 x ≤ est2026 y := by
  have aux : ∀ d, est2026 x ≤ est2026 (x + d) := by
    intro d
    induction d with
    | zero => simp
    | succ k ih =>
      have hstep := est2026_step_mono (x + k)
      have heq : x + (k + 1) = (x + k) + 1 := by omega
      rw [heq]
      omega
  have heq : x + (y - x) = y := by omega
  rw [← heq]
  exact aux (y - x)

end GermanLaw.EStG
