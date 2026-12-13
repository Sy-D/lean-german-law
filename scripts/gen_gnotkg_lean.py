#!/usr/bin/env python3
"""
Generate Lean 4 formalization of GNotKG § 34 Abs. 2 (Tabelle A & Tabelle B)
and Anlage 2 (92 statutory fee thresholds from €500 up to €3,000,000) directly
from the pinned official XML snapshot (BGBl. 2025 I Nr. 109, S. 18).
"""

from __future__ import annotations

import hashlib
import re
import xml.etree.ElementTree as ET
from pathlib import Path

XML_PATH = Path("/Users/simondoba/.t3/projects/lean-german-law/data/snapshots/gnotkg/BJNR258610013.xml")
OUT_LEAN = Path("/Users/simondoba/.t3/projects/lean-german-law/lean/GermanLaw/GNotKG/Section34AndAnlage2.lean")


def parse_euro_to_cents(s: str) -> int:
    s = re.sub(r"\s+", "", s.strip())
    if "," in s:
        euros, cents = s.split(",", 1)
        return int(euros) * 100 + int(cents.ljust(2, "0")[:2])
    return int(s) * 100


def extract_anlage2(xml_path: Path) -> list[tuple[int, int, int]]:
    root = ET.parse(xml_path).getroot()
    triples: list[tuple[int, int, int]] = []
    for n in root.findall(".//norm"):
        if (n.findtext("metadaten/enbez") or "").strip() == "Anlage 2":
            for row in n.findall(".//tbody/row"):
                cells = [" ".join("".join(e.itertext()).split()) for e in row.findall("entry")]
                for start in (0, 4, 8):
                    if start + 2 < len(cells) and cells[start] and cells[start + 1] and cells[start + 2]:
                        w = parse_euro_to_cents(cells[start])
                        a = parse_euro_to_cents(cells[start + 1])
                        b = parse_euro_to_cents(cells[start + 2])
                        triples.append((w, a, b))
    triples.sort(key=lambda x: x[0])
    assert len(triples) == 92, f"Expected 92 rows in GNotKG Anlage 2, got {len(triples)}"
    assert triples[0] == (50_000, 4_000, 1_500), f"Unexpected first row: {triples[0]}"
    assert triples[-1] == (300_000_000, 1_463_800, 493_500), f"Unexpected last row: {triples[-1]}"
    return triples


def main() -> None:
    sha = hashlib.sha256(XML_PATH.read_bytes()).hexdigest()
    triples = extract_anlage2(XML_PATH)

    rows_lean = ",\n".join(f"  ({w}, {a}, {b})" for w, a, b in triples)

    lean_code = f"""/-
  Auto-generated from pinned official XML:
    data/snapshots/gnotkg/BJNR258610013.xml
    SHA-256: {sha}
    Fundstelle Anlage 2: BGBl. 2025 I Nr. 109, S. 18

  Proves universal cent-level equivalence between GNotKG § 34 Abs. 2 (both
  Tabelle A and Tabelle B formulas) and all 92 statutory rows of Anlage 2
  across every single cent from €0.01 to €3,000,000.00 (300,000,000 cents),
  plus cross-statute equivalence GNotKG Tabelle A = GKG § 34 for all v : Nat.
-/

import GermanLaw.GKG.Section34AndAnlage2

namespace GermanLaw.GNotKG

def sourceXmlSha256 : String := "{sha}"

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
{rows_lean}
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

private theorem ceilDiv_mono {{a b d : Nat}} (h : a ≤ b) : ceilDiv a d ≤ ceilDiv b d := by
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

theorem feeA_mono {{x y : Nat}} (h : x ≤ y) : feeA x ≤ feeA y := by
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

theorem feeB_mono {{x y : Nat}} (h : x ≤ y) : feeB x ≤ feeB y := by
  have aux : ∀ d, feeB x ≤ feeB (x + d) := by
    intro d; induction d with
    | zero => simp
    | succ k ih =>
      have hstep := feeB_step_mono (x + k)
      rw [show x + (k + 1) = (x + k) + 1 by omega]; omega
  rw [show y = x + (y - x) by omega]; exact aux (y - x)

private theorem squeeze_interval
    (f : Nat → Nat)
    (hmono : ∀ {{a b}}, a ≤ b → f a ≤ f b)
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
"""
    OUT_LEAN.parent.mkdir(parents=True, exist_ok=True)
    OUT_LEAN.write_text(lean_code, encoding="utf-8")
    print(f"Generated {OUT_LEAN} ({len(triples)} rows, SHA-256={sha})")


if __name__ == "__main__":
    main()
