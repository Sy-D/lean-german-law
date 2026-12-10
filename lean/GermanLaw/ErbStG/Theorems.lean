import GermanLaw.ErbStG.Rules

/-!
# Formal Proofs & Verified Properties of ErbStG

Every theorem here is machine-checked by the Lean 4 kernel with:
- ZERO `sorry`
- ZERO custom `axiom`
- ZERO `native_decide`
-/

namespace GermanLaw.ErbStG

/-- Helper: `abrunden100` is monotone. -/
theorem abrunden100_mono {x y : Nat} (h : x ≤ y) : abrunden100 x ≤ abrunden100 y := by
  unfold abrunden100
  omega

/-- Helper: `abrunden100` increases by at most 100 when input increases by 100. -/
theorem abrunden100_add_100 (x : Nat) : abrunden100 (x + 100) = abrunden100 x + 100 := by
  unfold abrunden100
  omega

/--
**Theorem 1 (Proven Cliff Without § 19 Abs. 3):**
Without the Härteausgleich, inheriting 100 EUR more at 6,000,000 EUR in Class III
increases the tax by **1,200,050 EUR** (120,005,000 Cents) — a 12,000× marginal tax rate!
-/
theorem cliff_without_haerteausgleich :
    steuerOhneHaerteausgleichCent .III 6000100 - steuerOhneHaerteausgleichCent .III 6000000 = 120005000 := by
  decide

/--
**Theorem 2 (Proven Effect of § 19 Abs. 3 at the same witness):**
With the Härteausgleich, the exact same +100 EUR step at 6,000,000 EUR in Class III
increases the tax by only **75 EUR** (7,500 Cents).
-/
theorem haerteausgleich_fixes_class_III_witness :
    steuerMitHaerteausgleichCent .III 6000100 - steuerMitHaerteausgleichCent .III 6000000 = 7500 := by
  decide

/-- Split `b` cleanly across the 6 statutory bracket boundaries so `omega` closes each case directly. -/
private theorem split_brackets (b : Nat) :
    b < 75000 ∨ b = 75000 ∨
    (75000 < b ∧ b < 300000) ∨ b = 300000 ∨
    (300000 < b ∧ b < 600000) ∨ b = 600000 ∨
    (600000 < b ∧ b < 6000000) ∨ b = 6000000 ∨
    (6000000 < b ∧ b < 13000000) ∨ b = 13000000 ∨
    (13000000 < b ∧ b < 26000000) ∨ b = 26000000 ∨
    26000000 < b := by
  omega

private theorem bandFormelCent_step (r l pr cf b : Nat) (hr : r ≤ 75) (hcf : cf ≤ 75) :
    bandFormelCent r l pr cf b ≤ bandFormelCent r l pr cf (b + 1) ∧
    bandFormelCent r l pr cf (b + 1) - bandFormelCent r l pr cf b ≤ 75 := by
  unfold bandFormelCent
  have hmul : (b + 1) * r = b * r + r := by rw [Nat.add_mul, Nat.one_mul]
  have hmul2 : (b + 1 - l) * cf ≤ (b - l) * cf + cf := by
    by_cases hbl : l ≤ b
    · have : b + 1 - l = (b - l) + 1 := by omega
      rw [this, Nat.add_mul, Nat.one_mul]
      exact Nat.le_refl _
    · have : b - l = 0 := by omega
      have : b + 1 - l ≤ 1 := by omega
      have : (b + 1 - l) * cf ≤ 1 * cf := Nat.mul_le_mul_right cf this
      omega
  have hmul3 : (b - l) * cf ≤ (b + 1 - l) * cf := Nat.mul_le_mul_right cf (by omega)
  simp only [Nat.min_def]
  split <;> split <;> omega

private theorem steuerAufGerundetCent_step_I (b : Nat) :
    steuerAufGerundetCent .I b ≤ steuerAufGerundetCent .I (b + 1) ∧
    steuerAufGerundetCent .I (b + 1) - steuerAufGerundetCent .I b ≤ 75 := by
  rcases split_brackets b with
    h | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | h
  · unfold steuerAufGerundetCent; simp [show b ≤ 75000 by omega, show b + 1 ≤ 75000 by omega]; omega
  · subst h; unfold steuerAufGerundetCent bandFormelCent; simp
  · unfold steuerAufGerundetCent
    simp only [show ¬ b ≤ 75000 by omega, show b ≤ 300000 by omega,
               show ¬ b + 1 ≤ 75000 by omega, show b + 1 ≤ 300000 by omega, ↓reduceIte]
    exact bandFormelCent_step 11 75000 7 50 b (by omega) (by omega)
  · subst h; unfold steuerAufGerundetCent bandFormelCent; simp
  · unfold steuerAufGerundetCent
    simp only [show ¬ b ≤ 75000 by omega, show ¬ b ≤ 300000 by omega, show b ≤ 600000 by omega,
               show ¬ b + 1 ≤ 75000 by omega, show ¬ b + 1 ≤ 300000 by omega, show b + 1 ≤ 600000 by omega, ↓reduceIte]
    exact bandFormelCent_step 15 300000 11 50 b (by omega) (by omega)
  · subst h; unfold steuerAufGerundetCent bandFormelCent; simp
  · unfold steuerAufGerundetCent
    simp only [show ¬ b ≤ 75000 by omega, show ¬ b ≤ 300000 by omega, show ¬ b ≤ 600000 by omega, show b ≤ 6000000 by omega,
               show ¬ b + 1 ≤ 75000 by omega, show ¬ b + 1 ≤ 300000 by omega, show ¬ b + 1 ≤ 600000 by omega, show b + 1 ≤ 6000000 by omega, ↓reduceIte]
    exact bandFormelCent_step 19 600000 15 50 b (by omega) (by omega)
  · subst h; unfold steuerAufGerundetCent bandFormelCent; simp
  · unfold steuerAufGerundetCent
    simp only [show ¬ b ≤ 75000 by omega, show ¬ b ≤ 300000 by omega, show ¬ b ≤ 600000 by omega, show ¬ b ≤ 6000000 by omega, show b ≤ 13000000 by omega,
               show ¬ b + 1 ≤ 75000 by omega, show ¬ b + 1 ≤ 300000 by omega, show ¬ b + 1 ≤ 600000 by omega, show ¬ b + 1 ≤ 6000000 by omega, show b + 1 ≤ 13000000 by omega, ↓reduceIte]
    exact bandFormelCent_step 23 6000000 19 50 b (by omega) (by omega)
  · subst h; unfold steuerAufGerundetCent bandFormelCent; simp
  · unfold steuerAufGerundetCent
    simp only [show ¬ b ≤ 75000 by omega, show ¬ b ≤ 300000 by omega, show ¬ b ≤ 600000 by omega, show ¬ b ≤ 6000000 by omega, show ¬ b ≤ 13000000 by omega, show b ≤ 26000000 by omega,
               show ¬ b + 1 ≤ 75000 by omega, show ¬ b + 1 ≤ 300000 by omega, show ¬ b + 1 ≤ 600000 by omega, show ¬ b + 1 ≤ 6000000 by omega, show ¬ b + 1 ≤ 13000000 by omega, show b + 1 ≤ 26000000 by omega, ↓reduceIte]
    exact bandFormelCent_step 27 13000000 23 50 b (by omega) (by omega)
  · subst h; unfold steuerAufGerundetCent bandFormelCent; simp
  · unfold steuerAufGerundetCent
    simp only [show ¬ b ≤ 75000 by omega, show ¬ b ≤ 300000 by omega, show ¬ b ≤ 600000 by omega, show ¬ b ≤ 6000000 by omega, show ¬ b ≤ 13000000 by omega, show ¬ b ≤ 26000000 by omega,
               show ¬ b + 1 ≤ 75000 by omega, show ¬ b + 1 ≤ 300000 by omega, show ¬ b + 1 ≤ 600000 by omega, show ¬ b + 1 ≤ 6000000 by omega, show ¬ b + 1 ≤ 13000000 by omega, show ¬ b + 1 ≤ 26000000 by omega, ↓reduceIte]
    exact bandFormelCent_step 30 26000000 27 50 b (by omega) (by omega)

private theorem steuerAufGerundetCent_step_II (b : Nat) :
    steuerAufGerundetCent .II b ≤ steuerAufGerundetCent .II (b + 1) ∧
    steuerAufGerundetCent .II (b + 1) - steuerAufGerundetCent .II b ≤ 75 := by
  rcases split_brackets b with
    h | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | h
  · unfold steuerAufGerundetCent; simp [show b ≤ 75000 by omega, show b + 1 ≤ 75000 by omega]; omega
  · subst h; unfold steuerAufGerundetCent bandFormelCent; simp
  · unfold steuerAufGerundetCent
    simp only [show ¬ b ≤ 75000 by omega, show b ≤ 300000 by omega,
               show ¬ b + 1 ≤ 75000 by omega, show b + 1 ≤ 300000 by omega, ↓reduceIte]
    exact bandFormelCent_step 20 75000 15 50 b (by omega) (by omega)
  · subst h; unfold steuerAufGerundetCent bandFormelCent; simp
  · unfold steuerAufGerundetCent
    simp only [show ¬ b ≤ 75000 by omega, show ¬ b ≤ 300000 by omega, show b ≤ 600000 by omega,
               show ¬ b + 1 ≤ 75000 by omega, show ¬ b + 1 ≤ 300000 by omega, show b + 1 ≤ 600000 by omega, ↓reduceIte]
    exact bandFormelCent_step 25 300000 20 50 b (by omega) (by omega)
  · subst h; unfold steuerAufGerundetCent bandFormelCent; simp
  · unfold steuerAufGerundetCent
    simp only [show ¬ b ≤ 75000 by omega, show ¬ b ≤ 300000 by omega, show ¬ b ≤ 600000 by omega, show b ≤ 6000000 by omega,
               show ¬ b + 1 ≤ 75000 by omega, show ¬ b + 1 ≤ 300000 by omega, show ¬ b + 1 ≤ 600000 by omega, show b + 1 ≤ 6000000 by omega, ↓reduceIte]
    exact bandFormelCent_step 30 600000 25 50 b (by omega) (by omega)
  · subst h; unfold steuerAufGerundetCent bandFormelCent; simp
  · unfold steuerAufGerundetCent
    simp only [show ¬ b ≤ 75000 by omega, show ¬ b ≤ 300000 by omega, show ¬ b ≤ 600000 by omega, show ¬ b ≤ 6000000 by omega, show b ≤ 13000000 by omega,
               show ¬ b + 1 ≤ 75000 by omega, show ¬ b + 1 ≤ 300000 by omega, show ¬ b + 1 ≤ 600000 by omega, show ¬ b + 1 ≤ 6000000 by omega, show b + 1 ≤ 13000000 by omega, ↓reduceIte]
    exact bandFormelCent_step 35 6000000 30 75 b (by omega) (by omega)
  · subst h; unfold steuerAufGerundetCent bandFormelCent; simp
  · unfold steuerAufGerundetCent
    simp only [show ¬ b ≤ 75000 by omega, show ¬ b ≤ 300000 by omega, show ¬ b ≤ 600000 by omega, show ¬ b ≤ 6000000 by omega, show ¬ b ≤ 13000000 by omega, show b ≤ 26000000 by omega,
               show ¬ b + 1 ≤ 75000 by omega, show ¬ b + 1 ≤ 300000 by omega, show ¬ b + 1 ≤ 600000 by omega, show ¬ b + 1 ≤ 6000000 by omega, show ¬ b + 1 ≤ 13000000 by omega, show b + 1 ≤ 26000000 by omega, ↓reduceIte]
    exact bandFormelCent_step 40 13000000 35 75 b (by omega) (by omega)
  · subst h; unfold steuerAufGerundetCent bandFormelCent; simp
  · unfold steuerAufGerundetCent
    simp only [show ¬ b ≤ 75000 by omega, show ¬ b ≤ 300000 by omega, show ¬ b ≤ 600000 by omega, show ¬ b ≤ 6000000 by omega, show ¬ b ≤ 13000000 by omega, show ¬ b ≤ 26000000 by omega,
               show ¬ b + 1 ≤ 75000 by omega, show ¬ b + 1 ≤ 300000 by omega, show ¬ b + 1 ≤ 600000 by omega, show ¬ b + 1 ≤ 6000000 by omega, show ¬ b + 1 ≤ 13000000 by omega, show ¬ b + 1 ≤ 26000000 by omega, ↓reduceIte]
    exact bandFormelCent_step 43 26000000 40 75 b (by omega) (by omega)

private theorem steuerAufGerundetCent_step_III (b : Nat) :
    steuerAufGerundetCent .III b ≤ steuerAufGerundetCent .III (b + 1) ∧
    steuerAufGerundetCent .III (b + 1) - steuerAufGerundetCent .III b ≤ 75 := by
  by_cases h1 : b < 6000000
  · unfold steuerAufGerundetCent; simp [show b ≤ 6000000 by omega, show b + 1 ≤ 6000000 by omega]; omega
  · by_cases h2 : b = 6000000
    · subst h2; unfold steuerAufGerundetCent bandFormelCent; simp
    · unfold steuerAufGerundetCent
      simp only [show ¬ b ≤ 6000000 by omega, show ¬ b + 1 ≤ 6000000 by omega, ↓reduceIte]
      exact bandFormelCent_step 50 6000000 30 75 b (by omega) (by omega)

/-- Single-step monotonicity & 75% marginal cap for `steuerAufGerundetCent` (one variable `b`). -/
private theorem steuerAufGerundetCent_step (cl : Steuerklasse) (b : Nat) :
    steuerAufGerundetCent cl b ≤ steuerAufGerundetCent cl (b + 1) ∧
    steuerAufGerundetCent cl (b + 1) - steuerAufGerundetCent cl b ≤ 75 := by
  cases cl with
  | I => exact steuerAufGerundetCent_step_I b
  | II => exact steuerAufGerundetCent_step_II b
  | III => exact steuerAufGerundetCent_step_III b

private theorem steuerAufGerundetCent_mono_and_bound (cl : Steuerklasse) (a : Nat) :
    ∀ d : Nat,
      steuerAufGerundetCent cl a ≤ steuerAufGerundetCent cl (a + d) ∧
      steuerAufGerundetCent cl (a + d) - steuerAufGerundetCent cl a ≤ d * 75 := by
  intro d
  induction d with
  | zero => simp
  | succ k ih =>
    have hstep := steuerAufGerundetCent_step cl (a + k)
    have h1 : a + (k + 1) = (a + k) + 1 := by omega
    rw [h1]
    omega

/--
**Theorem 3 (Universal Monotonicity of § 19 Abs. 1 + Abs. 3 across ALL acquisitions):**
For EVERY tax class and EVERY pair of acquisitions `x ≤ y`,
`steuerMitHaerteausgleichCent cl x ≤ steuerMitHaerteausgleichCent cl y`.
-/
theorem steuer_mit_haerteausgleich_monotone (cl : Steuerklasse) (x y : Nat) (h : x ≤ y) :
    steuerMitHaerteausgleichCent cl x ≤ steuerMitHaerteausgleichCent cl y := by
  have hb : abrunden100 x ≤ abrunden100 y := abrunden100_mono h
  have hspec := (steuerAufGerundetCent_mono_and_bound cl (abrunden100 x) (abrunden100 y - abrunden100 x)).1
  have heq : abrunden100 x + (abrunden100 y - abrunden100 x) = abrunden100 y := by omega
  rw [heq] at hspec
  exact hspec

/--
**Theorem 4 (Universal No-Tax-Cliff Theorem for § 19 Abs. 1 + Abs. 3):**
For EVERY tax class and EVERY pair of 100-EUR-aligned acquisitions `x ≤ y`,
the additional tax NEVER exceeds 75% of the additional inheritance — in particular,
net after-tax inheritance is strictly non-decreasing (no >100% marginal tax cliff anywhere!).
-/
theorem haerteausgleich_marginal_bound_75pct (cl : Steuerklasse) (x y : Nat)
    (hx : x % 100 = 0) (hy : y % 100 = 0) (h : x ≤ y) :
    steuerMitHaerteausgleichCent cl y - steuerMitHaerteausgleichCent cl x ≤ (y - x) * 75 := by
  have hax : abrunden100 x = x := by unfold abrunden100; omega
  have hay : abrunden100 y = y := by unfold abrunden100; omega
  have hspec := (steuerAufGerundetCent_mono_and_bound cl x (y - x)).2
  have heq : x + (y - x) = y := by omega
  rw [heq] at hspec
  simpa [steuerMitHaerteausgleichCent, hax, hay] using hspec

/--
**Theorem 5 (Proven Statutory Discontinuity / Cliff in § 13c Abs. 1 Satz 2 ErbStG):**
Under Optionsverschonung (§ 13a Abs. 10), increasing favored business wealth by **1 EUR**
from 89,999,999 EUR to 90,000,000 EUR causes the relief percentage to drop abruptly
from **15% to 0%** — exposing an extra 13,500,000 EUR to tax immediately!
-/
theorem verschonung_option_cliff_at_90m :
    verschonungsabschlagProzent .option100 89999999 = 15 ∧
    verschonungsabschlagProzent .option100 90000000 = 0 := by
  decide

/--
**Theorem 6 (Regelverschonung § 13c Abs. 1 is already 0% at 89,750,000 EUR — no 90M cliff):**
-/
theorem verschonung_regel_zero_at_89_75m :
    verschonungsabschlagProzent .regel85 89749999 = 1 ∧
    verschonungsabschlagProzent .regel85 89750000 = 0 ∧
    verschonungsabschlagProzent .regel85 90000000 = 0 := by
  decide

/--
**Theorem 7 (§ 15 Abs. 1 & § 16 Abs. 1 Consistency):**
Parents/grandparents receive Steuerklasse I + 100,000 EUR allowance on death,
but Steuerklasse II + 20,000 EUR allowance on lifetime gifts.
-/
theorem eltern_tod_vs_schenkung :
    steuerklasse .vonTodesWegen .elternOderVoreltern = .I ∧
    persoenlicherFreibetragEuro .vonTodesWegen .elternOderVoreltern = 100000 ∧
    steuerklasse .schenkung .elternOderVoreltern = .II ∧
    persoenlicherFreibetragEuro .schenkung .elternOderVoreltern = 20000 := by
  decide

/--
**Theorem 8 (§ 15 Abs. 1 Stkl. II Nr. 7 & § 17 Abs. 2 Exact Age Boundaries):**
Verifies dissolved registered partner is Class II, and that a child aged 5 years + 1 day
falls into the "mehr als 5 bis zu 10 Jahren" band (41,000 EUR), while exact 5 years gets 52,000 EUR.
-/
theorem audit_regression_checks :
    steuerklasse .vonTodesWegen .lebenspartnerAufgehobenerLebenspartnerschaft = .II ∧
    steuerklasse .schenkung .lebenspartnerAufgehobenerLebenspartnerschaft = .II ∧
    versorgungsfreibetragBasisEuro .vonTodesWegen .kindOderStiefkind (some ⟨5, false⟩) = 52000 ∧
    versorgungsfreibetragBasisEuro .vonTodesWegen .kindOderStiefkind (some ⟨5, true⟩) = 41000 ∧
    versorgungsfreibetragBasisEuro .vonTodesWegen .kindOderStiefkind (some ⟨26, true⟩) = 10300 ∧
    versorgungsfreibetragBasisEuro .vonTodesWegen .kindOderStiefkind (some ⟨27, false⟩) = 0 := by
  decide

end GermanLaw.ErbStG
