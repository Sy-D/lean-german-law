/-
  Auto-generated from pinned official XML:
    data/snapshots/gnotkg/BJNR258610013.xml
    SHA-256: 1db1b510a027188b411f52d8e0986338939d4ef7db2e8e46121e94557865bd6b
    Fundstelle Anlage 2: BGBl. 2025 I Nr. 109, S. 18

  Proves universal cent-level equivalence between GNotKG § 34 Abs. 2 (both
  Tabelle A and Tabelle B formulas) and all 92 statutory rows of Anlage 2
  across every single cent from €0.01 to €3,000,000.00 (300,000,000 cents),
  plus cross-statute equivalence GNotKG Tabelle A = GKG § 34 for all v : Nat.
-/

import GermanLaw.GKG.Section34AndAnlage2

namespace GermanLaw.GNotKG

def sourceXmlSha256 : String := "1db1b510a027188b411f52d8e0986338939d4ef7db2e8e46121e94557865bd6b"

/-- Ceiling division `⌈n / d⌉` for positive `d`, matching "für jeden angefangenen Betrag". -/
def ceilDiv (n d : Nat) : Nat :=
  (n + d - 1) / d

/-- GNotKG § 34 Abs. 2 Tabelle A (all values and fees in Euro-cents). -/
def feeA (v : Nat) : Nat :=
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

/-- GNotKG § 34 Abs. 2 Tabelle B (11 rate bands up to €30,000,000 and above, in Euro-cents). -/
def feeB (v : Nat) : Nat :=
  if v ≤ 50000 then 1500
  else if v ≤ 200000 then
    1500 + ceilDiv (v - 50000) 50000 * 400
  else if v ≤ 1000000 then
    2700 + ceilDiv (v - 200000) 100000 * 600
  else if v ≤ 2500000 then
    7500 + ceilDiv (v - 1000000) 300000 * 800
  else if v ≤ 5000000 then
    11500 + ceilDiv (v - 2500000) 500000 * 1000
  else if v ≤ 20000000 then
    16500 + ceilDiv (v - 5000000) 1500000 * 2700
  else if v ≤ 50000000 then
    43500 + ceilDiv (v - 20000000) 3000000 * 5000
  else if v ≤ 500000000 then
    93500 + ceilDiv (v - 50000000) 5000000 * 8000
  else if v ≤ 1000000000 then
    813500 + ceilDiv (v - 500000000) 20000000 * 13000
  else if v ≤ 2000000000 then
    1138500 + ceilDiv (v - 1000000000) 25000000 * 15000
  else if v ≤ 3000000000 then
    1738500 + ceilDiv (v - 2000000000) 50000000 * 28000
  else
    2298500 + ceilDiv (v - 3000000000) 100000000 * 12000

/-- All 92 statutory rows of GNotKG Anlage 2 (BGBl. 2025 I Nr. 109, S. 18):
    `(Geschäftswert_bis_cents, TabelleA_cents, TabelleB_cents)`. -/
def anlage2 : List (Nat × Nat × Nat) := [
  (50000, 4000, 1500),
  (100000, 6100, 1900),
  (150000, 8200, 2300),
  (200000, 10300, 2700),
  (300000, 12550, 3300),
  (400000, 14800, 3900),
  (500000, 17050, 4500),
  (600000, 19300, 5100),
  (700000, 21550, 5700),
  (800000, 23800, 6300),
  (900000, 26050, 6900),
  (1000000, 28300, 7500),
  (1300000, 31350, 8300),
  (1600000, 34400, 9100),
  (1900000, 37450, 9900),
  (2200000, 40500, 10700),
  (2500000, 43550, 11500),
  (3000000, 47600, 12500),
  (3500000, 51650, 13500),
  (4000000, 55700, 14500),
  (4500000, 59750, 15500),
  (5000000, 63800, 16500),
  (6500000, 77800, 19200),
  (8000000, 91800, 21900),
  (9500000, 105800, 24600),
  (11000000, 119800, 27300),
  (12500000, 133800, 30000),
  (14000000, 147800, 32700),
  (15500000, 161800, 35400),
  (17000000, 175800, 38100),
  (18500000, 189800, 40800),
  (20000000, 203800, 43500),
  (23000000, 224800, 48500),
  (26000000, 245800, 53500),
  (29000000, 266800, 58500),
  (32000000, 287800, 63500),
  (35000000, 308800, 68500),
  (38000000, 329800, 73500),
  (41000000, 350800, 78500),
  (44000000, 371800, 83500),
  (47000000, 392800, 88500),
  (50000000, 413800, 93500),
  (55000000, 434800, 101500),
  (60000000, 455800, 109500),
  (65000000, 476800, 117500),
  (70000000, 497800, 125500),
  (75000000, 518800, 133500),
  (80000000, 539800, 141500),
  (85000000, 560800, 149500),
  (90000000, 581800, 157500),
  (95000000, 602800, 165500),
  (100000000, 623800, 173500),
  (105000000, 644800, 181500),
  (110000000, 665800, 189500),
  (115000000, 686800, 197500),
  (120000000, 707800, 205500),
  (125000000, 728800, 213500),
  (130000000, 749800, 221500),
  (135000000, 770800, 229500),
  (140000000, 791800, 237500),
  (145000000, 812800, 245500),
  (150000000, 833800, 253500),
  (155000000, 854800, 261500),
  (160000000, 875800, 269500),
  (165000000, 896800, 277500),
  (170000000, 917800, 285500),
  (175000000, 938800, 293500),
  (180000000, 959800, 301500),
  (185000000, 980800, 309500),
  (190000000, 1001800, 317500),
  (195000000, 1022800, 325500),
  (200000000, 1043800, 333500),
  (205000000, 1064800, 341500),
  (210000000, 1085800, 349500),
  (215000000, 1106800, 357500),
  (220000000, 1127800, 365500),
  (225000000, 1148800, 373500),
  (230000000, 1169800, 381500),
  (235000000, 1190800, 389500),
  (240000000, 1211800, 397500),
  (245000000, 1232800, 405500),
  (250000000, 1253800, 413500),
  (255000000, 1274800, 421500),
  (260000000, 1295800, 429500),
  (265000000, 1316800, 437500),
  (270000000, 1337800, 445500),
  (275000000, 1358800, 453500),
  (280000000, 1379800, 461500),
  (285000000, 1400800, 469500),
  (290000000, 1421800, 477500),
  (295000000, 1442800, 485500),
  (300000000, 1463800, 493500)
]

def lookupA (w : Nat) : List (Nat × Nat × Nat) → Option Nat
  | [] => none
  | (limit, a, _) :: rest => if w ≤ limit then some a else lookupA w rest

def lookupB (w : Nat) : List (Nat × Nat × Nat) → Option Nat
  | [] => none
  | (limit, _, b) :: rest => if w ≤ limit then some b else lookupB w rest

/-- **Cross-Statute Equivalence Theorem:** GNotKG § 34 Tabelle A is
    mathematically identical to GKG § 34 Abs. 1 for ALL `v : Nat` (unbounded). -/
theorem gnotkg_feeA_eq_gkg_fee (v : Nat) :
    feeA v = GermanLaw.GKG.gebuehrParagraph34Cent v := by
  have hsplit :
      v ≤ 50000 ∨ (50000 < v ∧ v ≤ 200000) ∨ (200000 < v ∧ v ≤ 1000000) ∨
      (1000000 < v ∧ v ≤ 2500000) ∨ (2500000 < v ∧ v ≤ 5000000) ∨
      (5000000 < v ∧ v ≤ 20000000) ∨ (20000000 < v ∧ v ≤ 50000000) ∨
      50000000 < v := by omega
  unfold feeA GermanLaw.GKG.gebuehrParagraph34Cent ceilDiv GermanLaw.GKG.ceilDiv
  rcases hsplit with h | ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩ | h
  · simp only [h, ↓reduceIte]
  · simp only [show ¬ v ≤ 50000 by omega, h2, show (v - 50000 == 0) = false by simp; omega, Bool.false_eq_true, ↓reduceIte]
  · simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, h2, show (v - 200000 == 0) = false by simp; omega, Bool.false_eq_true, ↓reduceIte]
  · simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, h2, show (v - 1000000 == 0) = false by simp; omega, Bool.false_eq_true, ↓reduceIte]
  · simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, h2, show (v - 2500000 == 0) = false by simp; omega, Bool.false_eq_true, ↓reduceIte]
  · simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, h2, show (v - 5000000 == 0) = false by simp; omega, Bool.false_eq_true, ↓reduceIte]
  · simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, show ¬ v ≤ 20000000 by omega, h2, show (v - 20000000 == 0) = false by simp; omega, Bool.false_eq_true, ↓reduceIte]
  · simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, show ¬ v ≤ 20000000 by omega, show ¬ v ≤ 50000000 by omega, show (v - 50000000 == 0) = false by simp; omega, Bool.false_eq_true, ↓reduceIte]

private theorem ceilDiv_mono {a b d : Nat} (h : a ≤ b) : ceilDiv a d ≤ ceilDiv b d := by
  unfold ceilDiv
  exact Nat.div_le_div_right (by omega)

private theorem split_bands_A (v : Nat) :
    v < 50000 ∨ v = 50000 ∨
    (50000 < v ∧ v < 200000) ∨ v = 200000 ∨
    (200000 < v ∧ v < 1000000) ∨ v = 1000000 ∨
    (1000000 < v ∧ v < 2500000) ∨ v = 2500000 ∨
    (2500000 < v ∧ v < 5000000) ∨ v = 5000000 ∨
    (5000000 < v ∧ v < 20000000) ∨ v = 20000000 ∨
    (20000000 < v ∧ v < 50000000) ∨ v = 50000000 ∨
    50000000 < v := by
  omega

private theorem feeA_step_mono (v : Nat) : feeA v ≤ feeA (v + 1) := by
  rcases split_bands_A v with
    h | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | h
  · unfold feeA; simp only [show v ≤ 50000 by omega, show v + 1 ≤ 50000 by omega, ↓reduceIte]; omega
  · subst h; unfold feeA ceilDiv; simp
  · unfold feeA; simp only [show ¬ v ≤ 50000 by omega, show v ≤ 200000 by omega, show ¬ v + 1 ≤ 50000 by omega, show v + 1 ≤ 200000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 2100 (ceilDiv_mono (by omega))) 4000
  · subst h; unfold feeA ceilDiv; simp
  · unfold feeA; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show v ≤ 1000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show v + 1 ≤ 1000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 2250 (ceilDiv_mono (by omega))) 10300
  · subst h; unfold feeA ceilDiv; simp
  · unfold feeA; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show v ≤ 2500000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show v + 1 ≤ 2500000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 3050 (ceilDiv_mono (by omega))) 28300
  · subst h; unfold feeA ceilDiv; simp
  · unfold feeA; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show v ≤ 5000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show ¬ v + 1 ≤ 2500000 by omega, show v + 1 ≤ 5000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 4050 (ceilDiv_mono (by omega))) 43550
  · subst h; unfold feeA ceilDiv; simp
  · unfold feeA; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, show v ≤ 20000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show ¬ v + 1 ≤ 2500000 by omega, show ¬ v + 1 ≤ 5000000 by omega, show v + 1 ≤ 20000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 14000 (ceilDiv_mono (by omega))) 63800
  · subst h; unfold feeA ceilDiv; simp
  · unfold feeA; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, show ¬ v ≤ 20000000 by omega, show v ≤ 50000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show ¬ v + 1 ≤ 2500000 by omega, show ¬ v + 1 ≤ 5000000 by omega, show ¬ v + 1 ≤ 20000000 by omega, show v + 1 ≤ 50000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 21000 (ceilDiv_mono (by omega))) 203800
  · subst h; unfold feeA ceilDiv; simp
  · unfold feeA; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, show ¬ v ≤ 20000000 by omega, show ¬ v ≤ 50000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show ¬ v + 1 ≤ 2500000 by omega, show ¬ v + 1 ≤ 5000000 by omega, show ¬ v + 1 ≤ 20000000 by omega, show ¬ v + 1 ≤ 50000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 21000 (ceilDiv_mono (by omega))) 413800

theorem feeA_mono {x y : Nat} (h : x ≤ y) : feeA x ≤ feeA y := by
  have aux : ∀ d, feeA x ≤ feeA (x + d) := by
    intro d; induction d with
    | zero => simp
    | succ k ih =>
      have hstep := feeA_step_mono (x + k)
      rw [show x + (k + 1) = (x + k) + 1 by omega]; omega
  rw [show y = x + (y - x) by omega]; exact aux (y - x)

private theorem split_bands_B (v : Nat) :
    v < 50000 ∨ v = 50000 ∨
    (50000 < v ∧ v < 200000) ∨ v = 200000 ∨
    (200000 < v ∧ v < 1000000) ∨ v = 1000000 ∨
    (1000000 < v ∧ v < 2500000) ∨ v = 2500000 ∨
    (2500000 < v ∧ v < 5000000) ∨ v = 5000000 ∨
    (5000000 < v ∧ v < 20000000) ∨ v = 20000000 ∨
    (20000000 < v ∧ v < 50000000) ∨ v = 50000000 ∨
    (50000000 < v ∧ v < 500000000) ∨ v = 500000000 ∨
    (500000000 < v ∧ v < 1000000000) ∨ v = 1000000000 ∨
    (1000000000 < v ∧ v < 2000000000) ∨ v = 2000000000 ∨
    (2000000000 < v ∧ v < 3000000000) ∨ v = 3000000000 ∨
    3000000000 < v := by
  omega

private theorem feeB_step_mono (v : Nat) : feeB v ≤ feeB (v + 1) := by
  rcases split_bands_B v with
    h | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | h
  · unfold feeB; simp only [show v ≤ 50000 by omega, show v + 1 ≤ 50000 by omega, ↓reduceIte]; omega
  · subst h; unfold feeB ceilDiv; simp
  · unfold feeB; simp only [show ¬ v ≤ 50000 by omega, show v ≤ 200000 by omega, show ¬ v + 1 ≤ 50000 by omega, show v + 1 ≤ 200000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 400 (ceilDiv_mono (by omega))) 1500
  · subst h; unfold feeB ceilDiv; simp
  · unfold feeB; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show v ≤ 1000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show v + 1 ≤ 1000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 600 (ceilDiv_mono (by omega))) 2700
  · subst h; unfold feeB ceilDiv; simp
  · unfold feeB; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show v ≤ 2500000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show v + 1 ≤ 2500000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 800 (ceilDiv_mono (by omega))) 7500
  · subst h; unfold feeB ceilDiv; simp
  · unfold feeB; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show v ≤ 5000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show ¬ v + 1 ≤ 2500000 by omega, show v + 1 ≤ 5000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 1000 (ceilDiv_mono (by omega))) 11500
  · subst h; unfold feeB ceilDiv; simp
  · unfold feeB; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, show v ≤ 20000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show ¬ v + 1 ≤ 2500000 by omega, show ¬ v + 1 ≤ 5000000 by omega, show v + 1 ≤ 20000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 2700 (ceilDiv_mono (by omega))) 16500
  · subst h; unfold feeB ceilDiv; simp
  · unfold feeB; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, show ¬ v ≤ 20000000 by omega, show v ≤ 50000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show ¬ v + 1 ≤ 2500000 by omega, show ¬ v + 1 ≤ 5000000 by omega, show ¬ v + 1 ≤ 20000000 by omega, show v + 1 ≤ 50000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 5000 (ceilDiv_mono (by omega))) 43500
  · subst h; unfold feeB ceilDiv; simp
  · unfold feeB; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, show ¬ v ≤ 20000000 by omega, show ¬ v ≤ 50000000 by omega, show v ≤ 500000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show ¬ v + 1 ≤ 2500000 by omega, show ¬ v + 1 ≤ 5000000 by omega, show ¬ v + 1 ≤ 20000000 by omega, show ¬ v + 1 ≤ 50000000 by omega, show v + 1 ≤ 500000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 8000 (ceilDiv_mono (by omega))) 93500
  · subst h; unfold feeB ceilDiv; simp
  · unfold feeB; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, show ¬ v ≤ 20000000 by omega, show ¬ v ≤ 50000000 by omega, show ¬ v ≤ 500000000 by omega, show v ≤ 1000000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show ¬ v + 1 ≤ 2500000 by omega, show ¬ v + 1 ≤ 5000000 by omega, show ¬ v + 1 ≤ 20000000 by omega, show ¬ v + 1 ≤ 50000000 by omega, show ¬ v + 1 ≤ 500000000 by omega, show v + 1 ≤ 1000000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 13000 (ceilDiv_mono (by omega))) 813500
  · subst h; unfold feeB ceilDiv; simp
  · unfold feeB; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, show ¬ v ≤ 20000000 by omega, show ¬ v ≤ 50000000 by omega, show ¬ v ≤ 500000000 by omega, show ¬ v ≤ 1000000000 by omega, show v ≤ 2000000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show ¬ v + 1 ≤ 2500000 by omega, show ¬ v + 1 ≤ 5000000 by omega, show ¬ v + 1 ≤ 20000000 by omega, show ¬ v + 1 ≤ 50000000 by omega, show ¬ v + 1 ≤ 500000000 by omega, show ¬ v + 1 ≤ 1000000000 by omega, show v + 1 ≤ 2000000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 15000 (ceilDiv_mono (by omega))) 1138500
  · subst h; unfold feeB ceilDiv; simp
  · unfold feeB; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, show ¬ v ≤ 20000000 by omega, show ¬ v ≤ 50000000 by omega, show ¬ v ≤ 500000000 by omega, show ¬ v ≤ 1000000000 by omega, show ¬ v ≤ 2000000000 by omega, show v ≤ 3000000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show ¬ v + 1 ≤ 2500000 by omega, show ¬ v + 1 ≤ 5000000 by omega, show ¬ v + 1 ≤ 20000000 by omega, show ¬ v + 1 ≤ 50000000 by omega, show ¬ v + 1 ≤ 500000000 by omega, show ¬ v + 1 ≤ 1000000000 by omega, show ¬ v + 1 ≤ 2000000000 by omega, show v + 1 ≤ 3000000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 28000 (ceilDiv_mono (by omega))) 1738500
  · subst h; unfold feeB ceilDiv; simp
  · unfold feeB; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, show ¬ v ≤ 20000000 by omega, show ¬ v ≤ 50000000 by omega, show ¬ v ≤ 500000000 by omega, show ¬ v ≤ 1000000000 by omega, show ¬ v ≤ 2000000000 by omega, show ¬ v ≤ 3000000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show ¬ v + 1 ≤ 2500000 by omega, show ¬ v + 1 ≤ 5000000 by omega, show ¬ v + 1 ≤ 20000000 by omega, show ¬ v + 1 ≤ 50000000 by omega, show ¬ v + 1 ≤ 500000000 by omega, show ¬ v + 1 ≤ 1000000000 by omega, show ¬ v + 1 ≤ 2000000000 by omega, show ¬ v + 1 ≤ 3000000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 12000 (ceilDiv_mono (by omega))) 2298500

theorem feeB_mono {x y : Nat} (h : x ≤ y) : feeB x ≤ feeB y := by
  have aux : ∀ d, feeB x ≤ feeB (x + d) := by
    intro d; induction d with
    | zero => simp
    | succ k ih =>
      have hstep := feeB_step_mono (x + k)
      rw [show x + (k + 1) = (x + k) + 1 by omega]; omega
  rw [show y = x + (y - x) by omega]; exact aux (y - x)

private theorem squeeze_interval
    (f : Nat → Nat)
    (hmono : ∀ {a b}, a ≤ b → f a ≤ f b)
    (prev limit fee v : Nat)
    (hlo : prev < v) (hhi : v ≤ limit)
    (h1 : f (prev + 1) = fee) (h2 : f limit = fee) :
    f v = fee := by
  have m1 : f (prev + 1) ≤ f v := hmono (by omega)
  have m2 : f v ≤ f limit := hmono hhi
  omega

private def rowsAgreeA (prev : Nat) : List (Nat × Nat × Nat) → Bool
  | [] => true
  | (limit, a, _) :: rest =>
    prev < limit && feeA (prev + 1) == a && feeA limit == a && rowsAgreeA limit rest

private def rowsAgreeB (prev : Nat) : List (Nat × Nat × Nat) → Bool
  | [] => true
  | (limit, _, b) :: rest =>
    prev < limit && feeB (prev + 1) == b && feeB limit == b && rowsAgreeB limit rest

private theorem lookupA_eq_of_agree (prev v : Nat) (rows : List (Nat × Nat × Nat))
    (hprev : prev < v) (hagree : rowsAgreeA prev rows = true) :
    ∀ fee, lookupA v rows = some fee → feeA v = fee := by
  induction rows generalizing prev with
  | nil => intro fee h; simp [lookupA] at h
  | cons hd tl ih =>
    rcases hd with ⟨limit, a, b⟩
    simp only [rowsAgreeA, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hagree
    rcases hagree with ⟨⟨⟨hord, hlo⟩, hhi⟩, hrest⟩
    intro fee hlk
    simp only [lookupA] at hlk
    by_cases hv : v ≤ limit
    · simp only [hv, ↓reduceIte, Option.some.injEq] at hlk
      subst hlk
      exact squeeze_interval feeA feeA_mono prev limit a v hprev hv hlo hhi
    · simp only [hv, ↓reduceIte] at hlk
      exact ih limit (by omega) hrest fee hlk

private theorem lookupB_eq_of_agree (prev v : Nat) (rows : List (Nat × Nat × Nat))
    (hprev : prev < v) (hagree : rowsAgreeB prev rows = true) :
    ∀ fee, lookupB v rows = some fee → feeB v = fee := by
  induction rows generalizing prev with
  | nil => intro fee h; simp [lookupB] at h
  | cons hd tl ih =>
    rcases hd with ⟨limit, a, b⟩
    simp only [rowsAgreeB, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hagree
    rcases hagree with ⟨⟨⟨hord, hlo⟩, hhi⟩, hrest⟩
    intro fee hlk
    simp only [lookupB] at hlk
    by_cases hv : v ≤ limit
    · simp only [hv, ↓reduceIte, Option.some.injEq] at hlk
      subst hlk
      exact squeeze_interval feeB feeB_mono prev limit b v hprev hv hlo hhi
    · simp only [hv, ↓reduceIte] at hlk
      exact ih limit (by omega) hrest fee hlk

private theorem lookupA_isSome_of_le_last (v : Nat) (rows : List (Nat × Nat × Nat))
    (hex : ∃ r ∈ rows, v ≤ r.1) :
    ∃ fee, lookupA v rows = some fee := by
  induction rows with
  | nil => rcases hex with ⟨_, hmem, _⟩; cases hmem
  | cons hd tl ih =>
    rcases hd with ⟨limit, a, b⟩
    simp only [lookupA]
    by_cases hv : v ≤ limit
    · exact ⟨a, by simp [hv]⟩
    · simp only [hv, ↓reduceIte]
      apply ih
      rcases hex with ⟨r, hmem, hr⟩
      cases hmem with
      | head => omega
      | tail _ htl => exact ⟨r, htl, hr⟩

private theorem lookupB_isSome_of_le_last (v : Nat) (rows : List (Nat × Nat × Nat))
    (hex : ∃ r ∈ rows, v ≤ r.1) :
    ∃ fee, lookupB v rows = some fee := by
  induction rows with
  | nil => rcases hex with ⟨_, hmem, _⟩; cases hmem
  | cons hd tl ih =>
    rcases hd with ⟨limit, a, b⟩
    simp only [lookupB]
    by_cases hv : v ≤ limit
    · exact ⟨b, by simp [hv]⟩
    · simp only [hv, ↓reduceIte]
      apply ih
      rcases hex with ⟨r, hmem, hr⟩
      cases hmem with
      | head => omega
      | tail _ htl => exact ⟨r, htl, hr⟩

private theorem anlage2_has_300m : (300000000, 1463800, 493500) ∈ anlage2 := by
  decide

/-- **Main Theorem 1 (Tabelle A, unconditional):** For EVERY cent `v` from €0.01 to €3,000,000.00
    (300,000,000 distinct values), `lookupA v anlage2 = some (feeA v)`. -/
theorem gnotkg_feeA_eq_anlage2_all_cents (v : Nat) (hv1 : 0 < v) (hv2 : v ≤ 300000000) :
    lookupA v anlage2 = some (feeA v) := by
  obtain ⟨fee, hlk⟩ := lookupA_isSome_of_le_last v anlage2 ⟨(300000000, 1463800, 493500), anlage2_has_300m, hv2⟩
  have heq := lookupA_eq_of_agree 0 v anlage2 hv1 (by decide) fee hlk
  rw [heq]; exact hlk

/-- **Main Theorem 2 (Tabelle B, unconditional):** For EVERY cent `v` from €0.01 to €3,000,000.00
    (300,000,000 distinct values), `lookupB v anlage2 = some (feeB v)`. -/
theorem gnotkg_feeB_eq_anlage2_all_cents (v : Nat) (hv1 : 0 < v) (hv2 : v ≤ 300000000) :
    lookupB v anlage2 = some (feeB v) := by
  obtain ⟨fee, hlk⟩ := lookupB_isSome_of_le_last v anlage2 ⟨(300000000, 1463800, 493500), anlage2_has_300m, hv2⟩
  have heq := lookupB_eq_of_agree 0 v anlage2 hv1 (by decide) fee hlk
  rw [heq]; exact hlk

end GermanLaw.GNotKG
