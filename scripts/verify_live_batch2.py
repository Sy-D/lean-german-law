#!/usr/bin/env python3
"""
Batch 2 live XML verification across high-impact unreviewed German federal law flags
(`References to missing paragraphs` in major statutes + remaining `Dead fines`).
Uses strict intra-statute filtering (rejects external citations & historical 'in der Fassung').
"""

from __future__ import annotations

import csv
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path

from verify_live_faults import EXTERNAL_CUE_RE, fetch_live_xml, parse_source_para, parse_target_ref

ROOT = Path(__file__).resolve().parent.parent
FLAGS_CSV = ROOT / "data" / "germany_law_flags" / "flags.csv"
OUT_JSON = ROOT / "reports" / "live_german_law_batch2.json"

ALREADY_AUDITED_SLUGS = {"awaffv", "eigv", "energiestv", "verstromg_3"}

PRIORITY_SLUGS = {
    "bgb", "stgb", "zpo", "stpo", "hgb", "aktg", "gmbhg", "inso",
    "estg", "ao_1977", "ustg_1980", "kstg_1977", "gewstg", "bewg",
    "kredwg", "wphg", "gwb", "enwg_2005", "eeg_2014", "tkg_2021",
    "sgb_1", "sgb_2", "sgb_3", "sgb_4", "sgb_5", "sgb_6", "sgb_7", "sgb_8", "sgb_9_2018", "sgb_10", "sgb_11", "sgb_12",
    "bimschg", "baugb", "stvg", "vwvfg", "vwgo", "fgo", "owig_1968",
    "gwg_2017", "zag_2018", "vag_2015", "kagb", "versvg", "b_rsg_2007",
    "aufenthg_2004", "asylvfg_1992", "urhg", "patg", "markeng", "uwg_2004",
}


def main() -> None:
    candidates = []
    with open(FLAGS_CSV) as f:
        for row in csv.DictReader(f):
            if row.get("kind") != "law":
                continue
            slug = row["path"].split("/")[0]
            if slug in ALREADY_AUDITED_SLUGS:
                continue
            cat = row["category"]
            if cat not in {"References to missing paragraphs", "Dead fines", "References to deleted provisions"}:
                continue
            if slug not in PRIORITY_SLUGS:
                continue
            ref = row.get("reference", "")
            summ = row.get("summary", "")
            if EXTERNAL_CUE_RE.search(ref) or EXTERNAL_CUE_RE.search(summ):
                continue
            if "in der" in summ and "Fassung" in summ:
                continue
            candidates.append(row)

    seen = set()
    selected = []
    for row in candidates:
        slug = row["path"].split("/")[0]
        src_p = parse_source_para(row["path"])
        tgt_p, tgt_abs = parse_target_ref(row["reference"])
        if not src_p or not tgt_p:
            continue
        # Skip self-references to a different Absatz when summary says just "Absatz X" without §
        key = (slug, src_p, tgt_p, tgt_abs)
        if key in seen:
            continue
        seen.add(key)
        selected.append((row, slug, src_p, tgt_p, tgt_abs))
        if len(selected) >= 20:
            break

    print(f"Batch 2 selected {len(selected)} candidates across {len({s[1] for s in selected})} major statutes.")

    xml_cache: dict[str, tuple[dict, dict[str, dict]]] = {}
    results = []

    for row, slug, src_p, tgt_p, tgt_abs in selected:
        if slug not in xml_cache:
            try:
                xml_cache[slug] = fetch_live_xml(slug)
            except Exception as e:
                results.append({"slug": slug, "status": "FETCH_ERROR", "error": str(e)})
                continue
        meta_info, norms_by_p = xml_cache[slug]
        src_norm = norms_by_p.get(src_p)
        tgt_norm = norms_by_p.get(tgt_p)

        if not src_norm or src_norm["is_repealed"]:
            continue

        # Check exact citation with Absatz in live source text
        if tgt_abs:
            pat = rf"§\s*{re.escape(tgt_p)}\s*(?:Absatz|Abs\.)\s*{re.escape(tgt_abs)}\b"
        else:
            pat = rf"§\s*{re.escape(tgt_p)}\b"
        m_pos = re.search(pat, src_norm["text"], re.IGNORECASE)
        if not m_pos:
            status = "CITATION_NOT_FOUND_IN_LIVE_XML"
            snippet = ""
        else:
            a = max(0, m_pos.start() - 140)
            b = min(len(src_norm["text"]), m_pos.end() + 200)
            snippet = src_norm["text"][a:b]
            # Extra filter: check right after match for external statute cue
            after = src_norm["text"][m_pos.end() : m_pos.end() + 70]
            if re.search(r"\b(?:des|der)\s+[A-ZÄÖÜ][A-Za-zÄÖÜäöüß\-]+gesetz|\b(?:des|der)\s+(?:BGB|StGB|HGB|AO|EStG|SGB|VwVfG|ZPO|StPO|EnWG|GWB|KWG|WpHG|UStG|BewG|AEUV|Verordnung)", after):
                status = "EXTERNAL_STATUTE_REF"
            elif "in der" in after and "Fassung" in after:
                status = "HISTORICAL_STATIC_REF"
            elif tgt_norm is None:
                status = "LIVE_CONFIRMED_TARGET_MISSING"
            elif tgt_norm["is_repealed"]:
                status = "LIVE_CONFIRMED_TARGET_REPEALED"
            elif tgt_abs and tgt_norm["absaetze"] and tgt_abs not in [x.lower() for x in tgt_norm["absaetze"]]:
                status = "LIVE_CONFIRMED_ABSATZ_MISSING"
            else:
                status = "TARGET_EXISTS_IN_LIVE_XML"

        results.append({
            "slug": slug,
            "statute_title": meta_info["title"],
            "source_url": meta_info["source_url"],
            "http_last_modified": meta_info["http_last_modified"],
            "xml_sha256": meta_info["xml_sha256"],
            "category": row["category"],
            "source_paragraph": f"§ {src_p}",
            "target_paragraph": f"§ {tgt_p}" + (f" Abs. {tgt_abs}" if tgt_abs else ""),
            "live_status": status,
            "source_live_snippet": snippet,
            "target_live_info": {
                "exists": tgt_norm is not None,
                "is_repealed": tgt_norm["is_repealed"] if tgt_norm else None,
                "titel": tgt_norm["titel"] if tgt_norm else None,
                "absaetze": tgt_norm["absaetze"] if tgt_norm else None,
            },
        })

    confirmed = [r for r in results if r.get("live_status", "").startswith("LIVE_CONFIRMED_")]
    summary = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "total_checked": len(results),
        "live_confirmed_count": len(confirmed),
        "confirmed_candidates": confirmed,
        "all_checked": results,
    }
    OUT_JSON.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(f"\nBatch 2 LIVE_CONFIRMED: {len(confirmed)} / {len(results)}")
    for i, c in enumerate(confirmed, 1):
        print(f"\n[{i}] {c['slug']} ({c['statute_title'][:55]})")
        print(f"    {c['source_paragraph']} -> {c['target_paragraph']} | {c['live_status']} | {c['category']}")
        print(f"    SRC: {c['source_live_snippet'][:220]}")
        print(f"    TGT: {c['target_live_info']}")


if __name__ == "__main__":
    main()
