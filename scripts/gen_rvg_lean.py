#!/usr/bin/env python3
"""
Parse pinned official RVG XML (BJNR078800004.xml) and generate a SHA-256-bound Lean 4
UNIVERSAL equivalence proof between § 13 Abs. 1 RVG (statutory formula) and Anlage 2 RVG
(all 42 enacted table rows) over EVERY SINGLE cent-valued dispute amount `vCent ∈ [1, 50_000_000]`
(€0.01 to €500,000.00)! Zero `sorry`, zero custom `axiom`, zero `native_decide`.
"""

from __future__ import annotations

import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
XML_PATH = ROOT / "data" / "snapshots" / "rvg" / "BJNR078800004.xml"
OUT_JSON = ROOT / "data" / "parsed" / "rvg_13_anlage2.json"
OUT_LEAN = ROOT / "lean" / "GermanLaw" / "RVG" / "Section13AndAnlage2.lean"


def parse_euro_int(s: str) -> int:
    return int(re.sub(r"[^\d]", "", s))


def parse_euro_cents(s: str) -> int:
    clean = re.sub(r"[^\d,]", "", s)
    if "," in clean:
        eur, ct = clean.split(",", 1)
        return int(eur) * 100 + int(ct.ljust(2, "0")[:2])
    return int(clean) * 100


def parse_anlage2(xml_path: Path) -> list[dict[str, int]]:
    root = ET.parse(xml_path).getroot()
    rows: list[dict[str, int]] = []
    for n in root.findall(".//norm"):
        if (n.findtext("metadaten/enbez") or "").strip() != "Anlage 2":
            continue
        for tr in n.findall(".//tbody/row"):
            cells = [" ".join(t.strip() for t in e.itertext() if t and t.strip()) for e in tr.findall("entry")]
            num_cells = [c for c in cells if re.search(r"\d", c)]
            # Anlage 2 prints two (value, fee) pairs per physical row (4 numeric cells, possibly with spacer col)
            for i in range(0, len(num_cells) - 1, 2):
                rows.append({
                    "gegenstandswert_bis_euro": parse_euro_int(num_cells[i]),
                    "gebuehr_cent": parse_euro_cents(num_cells[i + 1]),
                })
    rows.sort(key=lambda r: r["gegenstandswert_bis_euro"])
    assert len(rows) == 42, f"Expected 42 Anlage 2 rows, got {len(rows)}"
    return rows


def main() -> None:
    sha = hashlib.sha256(XML_PATH.read_bytes()).hexdigest()
    rows = parse_anlage2(XML_PATH)
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps({
        "xml_filename": XML_PATH.name,
        "xml_sha256": sha,
        "row_count": len(rows),
        "anlage2_rows": rows,
    }, indent=2, ensure_ascii=False))

    # Independent statutory band bases (in cents) from § 13 Abs. 1 RVG:
    # <= 500:      5150
    # <= 2,000:    5150 + 3 * 4150 = 17600
    # <= 10,000:   17600 + 8 * 5950 = 65200
    # <= 25,000:   65200 + 5 * 5500 = 92700
    # <= 50,000:   92700 + 5 * 8600 = 135700
    # <= 200,000:  135700 + 10 * 9950 = 235200
    # <= 500,000:  235200 + 10 * 14000 = 375200
    lines = [
        "/-!",
        "# RVG § 13 Abs. 1 vs. Anlage 2 — Universal Cent-Exact Equivalence Proof",
        "",
        f"Pinned official XML: `rvg/{XML_PATH.name}` (SHA-256: `{sha}`).",
        f"Contains all {len(rows)} rows of Anlage 2 RVG (BGBl. 2025 I Nr. 109, S. 30, up to €500,000.00)",
        "transcribed directly from XML, and independently encodes § 13 Abs. 1 RVG over exact Euro-Cents",
        "(`vCent : Nat`).",
        "",
        "Proves via a monotonicity squeeze theorem that `§ 13 Abs. 1` and `Anlage 2` agree",
        "unconditionally for **EVERY SINGLE CENT VALUE** `1 ≤ vCent ≤ 50_000_000` (all 50,000,000 values!).",
        "Zero `sorry`, zero custom `axiom`, zero `native_decide`.",
        "-/",
        "",
        "namespace GermanLaw.RVG",
        "",
        f'def sourceXmlSha256 : String := "{sha}"',
        "",
        "/-- Ceiling division `(n + d - 1) / d` for positive `d`, modeling 'jeden angefangenen Betrag'. -/",
        "def ceilDiv (n d : Nat) : Nat :=",
        "  if n == 0 then 0 else (n + d - 1) / d",
        "",
        "private theorem ceilDiv_mono {a b d : Nat} (h : a ≤ b) : ceilDiv a d ≤ ceilDiv b d := by",
        "  unfold ceilDiv",
        "  by_cases ha : a == 0",
        "  · simp [ha]",
        "  · have hb : (b == 0) = false := by simp at ha ⊢; omega",
        "    simp only [ha, hb, Bool.false_eq_true, ↓reduceIte]",
        "    apply Nat.div_le_div_right; omega",
        "",
        "/-- Independent encoding of § 13 Abs. 1 RVG (returning Euro-Cents) for `vCent : Nat`. -/",
        "def gebuehrParagraph13Cent (vCent : Nat) : Nat :=",
        "  if vCent ≤ 50000 then 5150",
        "  else if vCent ≤ 200000 then 5150 + ceilDiv (vCent - 50000) 50000 * 4150",
        "  else if vCent ≤ 1000000 then 17600 + ceilDiv (vCent - 200000) 100000 * 5950",
        "  else if vCent ≤ 2500000 then 65200 + ceilDiv (vCent - 1000000) 300000 * 5500",
        "  else if vCent ≤ 5000000 then 92700 + ceilDiv (vCent - 2500000) 500000 * 8600",
        "  else if vCent ≤ 20000000 then 135700 + ceilDiv (vCent - 5000000) 1500000 * 9950",
        "  else if vCent ≤ 50000000 then 235200 + ceilDiv (vCent - 20000000) 3000000 * 14000",
        "  else 375200 + ceilDiv (vCent - 50000000) 5000000 * 17500",
        "",
        "/-- Direct XML transcription of Anlage 2 RVG in Cents: `(gegenstandswert_bis_cent, gebuehr_cent)`. -/",
        "def anlage2RowsCent : List (Nat × Nat) := [",
    ]
    for r in rows:
        lines.append(f"  ({r['gegenstandswert_bis_euro'] * 100}, {r['gebuehr_cent']}),")
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def gebuehrAnlage2Cent (vCent : Nat) : Option Nat :=",
        "  (anlage2RowsCent.find? (fun row => vCent ≤ row.1)).map Prod.snd",
        "",
        "/-- Fractional-euro boundary witness: €500.00 -> €51.50, while €500.01 jumps to €93.00. -/",
        "theorem rvg_cent_boundary_500_01 :",
        "    gebuehrParagraph13Cent 50000 = 5150 ∧",
        "    gebuehrParagraph13Cent 50001 = 9300 ∧",
        "    gebuehrAnlage2Cent 50001 = some 9300 := by",
        "  decide",
        "",
        "private theorem split_rvg_bands (v : Nat) :",
        "    v < 50000 ∨ v = 50000 ∨",
        "    (50000 < v ∧ v < 200000) ∨ v = 200000 ∨",
        "    (200000 < v ∧ v < 1000000) ∨ v = 1000000 ∨",
        "    (1000000 < v ∧ v < 2500000) ∨ v = 2500000 ∨",
        "    (2500000 < v ∧ v < 5000000) ∨ v = 5000000 ∨",
        "    (5000000 < v ∧ v < 20000000) ∨ v = 20000000 ∨",
        "    (20000000 < v ∧ v < 50000000) ∨ v = 50000000 ∨",
        "    50000000 < v := by",
        "  omega",
        "",
        "theorem gebuehrParagraph13Cent_step_mono (v : Nat) :",
        "    gebuehrParagraph13Cent v ≤ gebuehrParagraph13Cent (v + 1) := by",
        "  rcases split_rvg_bands v with",
        "    h | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | ⟨h1, h2⟩ | h | h",
        "  · unfold gebuehrParagraph13Cent; simp only [show v ≤ 50000 by omega, show v + 1 ≤ 50000 by omega, ↓reduceIte]; omega",
        "  · subst h; unfold gebuehrParagraph13Cent ceilDiv; simp",
        "  · unfold gebuehrParagraph13Cent; simp only [show ¬ v ≤ 50000 by omega, show v ≤ 200000 by omega, show ¬ v + 1 ≤ 50000 by omega, show v + 1 ≤ 200000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 4150 (ceilDiv_mono (by omega))) 5150",
        "  · subst h; unfold gebuehrParagraph13Cent ceilDiv; simp",
        "  · unfold gebuehrParagraph13Cent; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show v ≤ 1000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show v + 1 ≤ 1000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 5950 (ceilDiv_mono (by omega))) 17600",
        "  · subst h; unfold gebuehrParagraph13Cent ceilDiv; simp",
        "  · unfold gebuehrParagraph13Cent; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show v ≤ 2500000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show v + 1 ≤ 2500000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 5500 (ceilDiv_mono (by omega))) 65200",
        "  · subst h; unfold gebuehrParagraph13Cent ceilDiv; simp",
        "  · unfold gebuehrParagraph13Cent; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show v ≤ 5000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show ¬ v + 1 ≤ 2500000 by omega, show v + 1 ≤ 5000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 8600 (ceilDiv_mono (by omega))) 92700",
        "  · subst h; unfold gebuehrParagraph13Cent ceilDiv; simp",
        "  · unfold gebuehrParagraph13Cent; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, show v ≤ 20000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show ¬ v + 1 ≤ 2500000 by omega, show ¬ v + 1 ≤ 5000000 by omega, show v + 1 ≤ 20000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 9950 (ceilDiv_mono (by omega))) 135700",
        "  · subst h; unfold gebuehrParagraph13Cent ceilDiv; simp",
        "  · unfold gebuehrParagraph13Cent; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, show ¬ v ≤ 20000000 by omega, show v ≤ 50000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show ¬ v + 1 ≤ 2500000 by omega, show ¬ v + 1 ≤ 5000000 by omega, show ¬ v + 1 ≤ 20000000 by omega, show v + 1 ≤ 50000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 14000 (ceilDiv_mono (by omega))) 235200",
        "  · subst h; unfold gebuehrParagraph13Cent ceilDiv; simp",
        "  · unfold gebuehrParagraph13Cent; simp only [show ¬ v ≤ 50000 by omega, show ¬ v ≤ 200000 by omega, show ¬ v ≤ 1000000 by omega, show ¬ v ≤ 2500000 by omega, show ¬ v ≤ 5000000 by omega, show ¬ v ≤ 20000000 by omega, show ¬ v ≤ 50000000 by omega, show ¬ v + 1 ≤ 50000 by omega, show ¬ v + 1 ≤ 200000 by omega, show ¬ v + 1 ≤ 1000000 by omega, show ¬ v + 1 ≤ 2500000 by omega, show ¬ v + 1 ≤ 5000000 by omega, show ¬ v + 1 ≤ 20000000 by omega, show ¬ v + 1 ≤ 50000000 by omega, ↓reduceIte]; exact Nat.add_le_add_left (Nat.mul_le_mul_right 17500 (ceilDiv_mono (by omega))) 375200",
        "",
        "/-- Universal monotonicity of § 13 Abs. 1 RVG over all dispute values `x ≤ y`. -/",
        "theorem gebuehrParagraph13Cent_mono {x y : Nat} (h : x ≤ y) :",
        "    gebuehrParagraph13Cent x ≤ gebuehrParagraph13Cent y := by",
        "  have aux : ∀ d, gebuehrParagraph13Cent x ≤ gebuehrParagraph13Cent (x + d) := by",
        "    intro d; induction d with",
        "    | zero => simp",
        "    | succ k ih =>",
        "      have hstep := gebuehrParagraph13Cent_step_mono (x + k)",
        "      rw [show x + (k + 1) = (x + k) + 1 by omega]; omega",
        "  rw [show y = x + (y - x) by omega]; exact aux (y - x)",
        "",
        "private theorem squeeze_interval (prev limit fee v : Nat)",
        "    (hlo : prev < v) (hhi : v ≤ limit)",
        "    (h1 : gebuehrParagraph13Cent (prev + 1) = fee)",
        "    (h2 : gebuehrParagraph13Cent limit = fee) :",
        "    gebuehrParagraph13Cent v = fee := by",
        "  have m1 : gebuehrParagraph13Cent (prev + 1) ≤ gebuehrParagraph13Cent v := gebuehrParagraph13Cent_mono (by omega)",
        "  have m2 : gebuehrParagraph13Cent v ≤ gebuehrParagraph13Cent limit := gebuehrParagraph13Cent_mono hhi",
        "  omega",
        "",
        "private def rowsAgreeWithFormula (prev : Nat) : List (Nat × Nat) → Bool",
        "  | [] => true",
        "  | (limit, fee) :: rest =>",
        "    prev < limit &&",
        "    gebuehrParagraph13Cent (prev + 1) == fee &&",
        "    gebuehrParagraph13Cent limit == fee &&",
        "    rowsAgreeWithFormula limit rest",
        "",
        "private theorem find_eq_formula_of_rowsAgree (prev v : Nat) (rows : List (Nat × Nat))",
        "    (hprev : prev < v) (hagree : rowsAgreeWithFormula prev rows = true) :",
        "    ∀ fee, (rows.find? (fun r => v ≤ r.1)).map Prod.snd = some fee →",
        "      gebuehrParagraph13Cent v = fee := by",
        "  induction rows generalizing prev with",
        "  | nil => intro fee h; simp at h",
        "  | cons hd tl ih =>",
        "    rcases hd with ⟨limit, rowFee⟩",
        "    simp only [rowsAgreeWithFormula, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hagree",
        "    rcases hagree with ⟨⟨⟨hord, hlo⟩, hhi⟩, hrest⟩",
        "    intro fee hfind",
        "    simp only [List.find?] at hfind",
        "    by_cases hv : v ≤ limit",
        "    · simp only [decide_eq_true hv, Option.map_some, Option.some.injEq] at hfind",
        "      subst hfind",
        "      exact squeeze_interval prev limit rowFee v hprev hv hlo hhi",
        "    · simp only [decide_eq_false hv] at hfind",
        "      exact ih limit (by omega) hrest fee hfind",
        "",
        "private theorem find_isSome_of_le_last (v : Nat) (rows : List (Nat × Nat))",
        "    (hex : ∃ r ∈ rows, v ≤ r.1) :",
        "    ∃ fee, (rows.find? (fun r => v ≤ r.1)).map Prod.snd = some fee := by",
        "  induction rows with",
        "  | nil => rcases hex with ⟨_, hmem, _⟩; cases hmem",
        "  | cons hd tl ih =>",
        "    simp only [List.find?]",
        "    by_cases hv : v ≤ hd.1",
        "    · exact ⟨hd.2, by simp [decide_eq_true hv]⟩",
        "    · simp only [decide_eq_false hv]",
        "      apply ih",
        "      rcases hex with ⟨r, hmem, hr⟩",
        "      cases hmem with",
        "      | head => omega",
        "      | tail _ htl => exact ⟨r, htl, hr⟩",
        "",
        "private theorem anlage2_rowsAgree : rowsAgreeWithFormula 0 anlage2RowsCent = true := by",
        "  decide",
        "",
        "theorem rvg_anlage2_row_count : anlage2RowsCent.length = 42 := by",
        "  decide",
        "",
        "/--",
        "**MAIN UNCONDITIONAL THEOREM:** For EVERY cent-valued dispute amount from €0.01 to €500,000.00",
        "(all 50,000,000 values), `Anlage 2 RVG` is defined and equals `§ 13 Abs. 1 RVG`.",
        "-/",
        "theorem rvg_sec13_equals_anlage2_for_all_50m_cents (vCent : Nat)",
        "    (hlo : 1 ≤ vCent) (hhi : vCent ≤ 50000000) :",
        "    gebuehrAnlage2Cent vCent = some (gebuehrParagraph13Cent vCent) := by",
        "  have hmem : (50000000, 375200) ∈ anlage2RowsCent := by decide",
        "  obtain ⟨fee, hfind⟩ := find_isSome_of_le_last vCent anlage2RowsCent ⟨(50000000, 375200), hmem, hhi⟩",
        "  have heq := find_eq_formula_of_rowsAgree 0 vCent anlage2RowsCent (by omega) anlage2_rowsAgree fee hfind",
        "  unfold gebuehrAnlage2Cent",
        "  rw [hfind, heq]",
        "",
        "end GermanLaw.RVG",
        "",
    ]

    OUT_LEAN.parent.mkdir(parents=True, exist_ok=True)
    OUT_LEAN.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated {OUT_LEAN} ({len(rows)} rows, SHA-256={sha[:16]}...)")


if __name__ == "__main__":
    main()
