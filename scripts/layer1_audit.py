#!/usr/bin/env python3
"""Layer 1 static structure, citation graph, and formalizability audit for ErbStG."""

from __future__ import annotations

import json
import re
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARSED_PATH = ROOT / "data" / "parsed" / "erbstg_1974.json"
OUT_PATH = ROOT / "reports" / "layer1_erbstg_audit.json"

# Match German statutory citations like "§ 13a Absatz 1 Satz 2", "§§ 16 und 17", "§ 19 Abs. 3"
CITE_RE = re.compile(
    r"(§§?)\s*(\d+[a-z]?)(?:\s*(?:Absatz|Abs\.)\s*(\d+[a-z]?))?"
    r"(?:\s*(?:Satz|S\.)\s*(\d+))?"
    r"(?:\s*(?:Nummer|Nr\.)\s*(\d+[a-z]?))?"
    r"(?:\s+(?:des|der)\s+([A-ZÄÖÜ][A-Za-zÄÖÜäöüß\-]+(?:\s+[A-ZÄÖÜ][A-Za-zÄÖÜäöüß\-]+)?)|"
    r"\s+(EStG|BewG|BGB|AO|KStG|UStG|GewStG|HGB|FGO|ErbStG|ErbStDV|StBerG|PartGG|LPartG|InvStG|AStG|UmwStG|GrEStG|SGB|GG|AEUV|EWR))?"
)

EXTERNAL_STATUTES = {
    "EStG", "BewG", "BGB", "AO", "KStG", "UStG", "GewStG", "HGB", "FGO",
    "ErbStDV", "StBerG", "PartGG", "LPartG", "InvStG", "AStG", "UmwStG",
    "GrEStG", "SGB", "GG", "AEUV", "EWR",
    "Bewertungsgesetzes", "Einkommensteuergesetzes", "Bürgerlichen Gesetzbuchs",
    "Abgabenordnung", "Körperschaftsteuergesetzes", "Handelsgesetzbuchs",
    "Außensteuergesetzes", "Umwandlungssteuergesetzes", "Grunderwerbsteuergesetzes",
    "Finanzgerichtsordnung", "Investmentsteuergesetzes", "Lebenspartnerschaftsgesetzes",
}

COMPUTATIONAL_PATTERNS = [
    re.compile(rf"\b{re.escape(k)}\b") for k in [
        "Euro", "Prozent", "Steuersatz", "Steuersätze", "Freibetrag", "Freibeträge",
        "Steuerklasse", "Wertstufe", "abgerundet", "aufgerundet", "ermäßigt",
        "Abschlag", "Höchstbetrag", "Tarif", "Unterschiedsbetrag",
        "Hundertsatz", "Vomhundertsatz", "begrenzt", "Faktor",
    ]
]
PROCEDURAL_PATTERNS = [
    re.compile(rf"\b{re.escape(k)}\b") for k in [
        "Finanzamt", "Steuererklärung", "Anzeige", "Bescheid", "Zuständigkeit",
        "Verwaltung", "Bekanntgabe", "Stundung", "Erlaß", "Erlass", "Ermächtigung",
        "Rechtsverordnung", "Zustimmung des Bundesrates",
    ]
]


def classify_norm(norm: dict) -> str:
    enbez = norm["enbez"]
    text = norm["text"]
    titel = norm["titel"]
    if not (enbez.startswith("§") or enbez.startswith("Art.") or enbez.startswith("Art ")):
        return "structural"
    if titel.strip() == "(weggefallen)" or text.strip() in {"(weggefallen)", ""}:
        return "repealed"
    tl = titel.lower()
    if any(k in tl for k in ["anwendung des gesetzes", "anwendungsvorschrift", "übergang", "inkrafttreten", "neufassung"]):
        return "transitional"
    comp_hits = sum(1 for p in COMPUTATIONAL_PATTERNS if p.search(text))
    proc_hits = sum(1 for p in PROCEDURAL_PATTERNS if p.search(text))
    if comp_hits >= 2:
        return "computational"
    if proc_hits >= 2 and comp_hits == 0:
        return "procedural"
    if comp_hits >= 1:
        return "mixed_computational"
    return "definitional_or_legal"


def main() -> None:
    t0 = time.perf_counter()
    data = json.loads(PARSED_PATH.read_text())
    norms = data["norms"]

    # Build index of valid § numbers and their Absatz numbers
    valid_paragraphs: dict[str, set[str]] = {}
    repealed_paragraphs: set[str] = set()
    for n in norms:
        m = re.match(r"^§\s*(\d+[a-z]?)$", n["enbez"].strip())
        if not m:
            continue
        pnum = m.group(1)
        if n["titel"].strip() == "(weggefallen)" or n["text"].strip() in {"(weggefallen)", ""}:
            repealed_paragraphs.add(pnum)
        abs_set = {a["absatz"] for a in n["absaetze"] if a["absatz"] is not None}
        valid_paragraphs[pnum] = abs_set

    category_counts = Counter()
    norm_summaries = []
    citations = []
    broken_internal = []
    repealed_refs = []
    external_counter = Counter()

    for n in norms:
        cat = classify_norm(n)
        category_counts[cat] += 1
        norm_summaries.append({
            "enbez": n["enbez"],
            "titel": n["titel"],
            "category": cat,
            "absatz_count": n["absatz_count"],
            "char_count": n["char_count"],
            "has_table": n["has_table"],
        })

        src = n["enbez"] or f"norm[{n['index']}]"
        text = n["text"]
        for m in CITE_RE.finditer(text):
            target_p = m.group(2)
            target_abs = m.group(3)
            ext1, ext2 = m.group(6), m.group(7)
            ext = ext2 or (ext1 if ext1 in EXTERNAL_STATUTES else None)
            # Also check immediately following window (up to 45 chars) for external law mentions
            after = text[m.end() : m.end() + 45]
            if not ext:
                for stat in EXTERNAL_STATUTES:
                    if re.search(rf"\b{re.escape(stat)}\b", after):
                        ext = stat
                        break

            cite_rec = {
                "source": src,
                "raw": m.group(0),
                "target_paragraph": target_p,
                "target_absatz": target_abs,
                "external_statute": ext,
                "snippet": text[max(0, m.start() - 30) : min(len(text), m.end() + 50)],
            }
            citations.append(cite_rec)

            if ext:
                external_counter[ext] += 1
            else:
                if target_p not in valid_paragraphs:
                    broken_internal.append({**cite_rec, "reason": "missing_paragraph"})
                elif target_p in repealed_paragraphs:
                    repealed_refs.append({**cite_rec, "reason": "cites_repealed_paragraph"})
                elif target_abs and valid_paragraphs[target_p] and target_abs not in valid_paragraphs[target_p]:
                    broken_internal.append({
                        **cite_rec,
                        "reason": "missing_absatz",
                        "available_absaetze": sorted(valid_paragraphs[target_p]),
                    })

    elapsed = time.perf_counter() - t0
    formalizable_cats = {"computational", "mixed_computational"}
    formalizable_norms = [s for s in norm_summaries if s["category"] in formalizable_cats]
    formalizable_absaetze = sum(s["absatz_count"] for s in formalizable_norms)
    total_para_absaetze = sum(s["absatz_count"] for s in norm_summaries if s["enbez"].startswith("§"))

    report = {
        "statute": "ErbStG",
        "elapsed_seconds": round(elapsed, 4),
        "total_norms": len(norms),
        "active_paragraphs": len(valid_paragraphs) - len(repealed_paragraphs),
        "repealed_paragraphs": sorted(repealed_paragraphs),
        "category_breakdown": dict(category_counts),
        "formalizable_share": {
            "norms": len(formalizable_norms),
            "of_active_paragraphs": len(valid_paragraphs) - len(repealed_paragraphs),
            "norm_pct": round(100 * len(formalizable_norms) / max(1, len(valid_paragraphs) - len(repealed_paragraphs)), 1),
            "absaetze": formalizable_absaetze,
            "total_paragraph_absaetze": total_para_absaetze,
            "absatz_pct": round(100 * formalizable_absaetze / max(1, total_para_absaetze), 1),
        },
        "citations_total": len(citations),
        "citations_internal": sum(1 for c in citations if not c["external_statute"]),
        "citations_external": sum(1 for c in citations if c["external_statute"]),
        "top_external_statutes": external_counter.most_common(12),
        "broken_internal_candidates": broken_internal,
        "repealed_reference_candidates": repealed_refs,
        "norms": norm_summaries,
    }

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(report, indent=2, ensure_ascii=False))

    # Print concise summary
    print(f"Elapsed: {report['elapsed_seconds']}s")
    print(f"Active paragraphs: {report['active_paragraphs']}, Repealed: {report['repealed_paragraphs']}")
    print("Categories:", report["category_breakdown"])
    print("Formalizable share:", report["formalizable_share"])
    print(f"Citations: total={report['citations_total']} internal={report['citations_internal']} external={report['citations_external']}")
    print("Top external:", report["top_external_statutes"][:8])
    print(f"Broken internal candidates: {len(broken_internal)}")
    for b in broken_internal[:10]:
        print("  BROKEN:", b["source"], "->", b["raw"], "|", b["reason"], "|", b["snippet"])
    print(f"Repealed ref candidates: {len(repealed_refs)}")
    for r in repealed_refs[:10]:
        print("  REPEALED:", r["source"], "->", r["raw"], "|", r["snippet"])


if __name__ == "__main__":
    main()
