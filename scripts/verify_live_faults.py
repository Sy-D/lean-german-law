#!/usr/bin/env python3
"""
Select high-impact unreviewed German federal law candidates (Dead fines,
Fines citing missing provisions, Missing paragraph refs in major laws)
from germany-law/flags.csv, download their LIVE official XML from
gesetze-im-internet.de TODAY, and verify whether the defect still exists
in the live official consolidated text.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import time
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FLAGS_CSV = ROOT / "data" / "germany_law_flags" / "flags.csv"
SNAP_ROOT = ROOT / "data" / "snapshots" / "live_audit"
OUT_JSON = ROOT / "reports" / "live_german_law_candidates.json"

MAJOR_SLUGS = {
    "b_rsg_2007", "awaffv", "enwg_2005", "eeg_2014", "energiestv", "eigv",
    "estg", "ao_1977", "ustg_1980", "kredwg", "wphg", "gwb", "bgb", "stgb",
    "owig_1968", "sgb_5", "sgb_6", "sgb_3", "tkg_2021", "bimschg", "stvg",
    "baugb", "hgb", "aktg", "gmbhg", "insO", "vwvfg", "netzdg", "gwg_2017",
    "zag_2018", "vag_2015", "kagb", "versvg", "wp_g", "fgo", "zpo",
}

EXTERNAL_CUE_RE = re.compile(
    r"\b(?:des|der)\s+(?:Strafgesetzbuch|Energiewirtschaftsgesetz|Straßenverkehrsgesetz|"
    r"Lebensmittel|Bundes-|Verordnung\s*\(EU\)|Handelsgesetzbuch|Bürgerlichen\s+Gesetzbuch|"
    r"Abgabenordnung|Einkommensteuergesetz|Kreditwesengesetz|Wertpapierhandelsgesetz|"
    r"Sozialgesetzbuch|Außenwirtschaftsverordnung)",
    re.IGNORECASE,
)


def extract_text(elem: ET.Element | None) -> str:
    if elem is None:
        return ""
    return " ".join("".join(elem.itertext()).split())


def fetch_live_xml(slug: str) -> tuple[dict, dict[str, dict]]:
    """Fetch live xml.zip from gesetze-im-internet.de and index all norms by normalized § number."""
    url = f"https://www.gesetze-im-internet.de/{slug}/xml.zip"
    snap_dir = SNAP_ROOT / slug
    snap_dir.mkdir(parents=True, exist_ok=True)
    time.sleep(0.25)
    req = urllib.request.Request(url, headers={"User-Agent": "lean-german-law/0.1"})
    with urllib.request.urlopen(req, timeout=25) as resp:
        zbytes = resp.read()
        last_mod = resp.headers.get("Last-Modified")

    (snap_dir / "xml.zip").write_bytes(zbytes)
    with zipfile.ZipFile(io.BytesIO(zbytes)) as zf:
        xml_name = [n for n in zf.namelist() if n.endswith(".xml")][0]
        xbytes = zf.read(xml_name)
    (snap_dir / xml_name).write_bytes(xbytes)

    root = ET.fromstring(xbytes)
    norms_by_p: dict[str, dict] = {}
    statute_title = ""
    for norm in root.findall("norm"):
        meta = norm.find("metadaten")
        textdaten = norm.find("textdaten")
        if meta is None:
            continue
        if not statute_title:
            lt = extract_text(meta.find("langue"))
            if lt:
                statute_title = lt
        enbez = extract_text(meta.find("enbez"))
        titel = extract_text(meta.find("titel"))
        text_elem = textdaten.find("text") if textdaten is not None else None
        full_text = extract_text(text_elem)
        abs_nums = []
        if text_elem is not None:
            for p in text_elem.findall(".//P"):
                t = extract_text(p)
                m_abs = re.match(r"^\((\d+[a-z]?)\)", t)
                if m_abs:
                    abs_nums.append(m_abs.group(1))
        m = re.match(r"^(?:§|Art\.?)\s*(\d+[a-z]?)$", enbez.strip())
        if m:
            norms_by_p[m.group(1).lower()] = {
                "enbez": enbez,
                "titel": titel,
                "absaetze": abs_nums,
                "is_repealed": titel.strip() == "(weggefallen)" or full_text.strip() in {"(weggefallen)", ""},
                "text": full_text,
            }

    meta_info = {
        "slug": slug,
        "title": statute_title,
        "source_url": url,
        "http_last_modified": last_mod,
        "fetched_at_utc": datetime.now(timezone.utc).isoformat(),
        "xml_filename": xml_name,
        "xml_sha256": hashlib.sha256(xbytes).hexdigest(),
        "indexed_paragraphs": len(norms_by_p),
    }
    return meta_info, norms_by_p


def parse_source_para(path: str) -> str | None:
    # e.g. b_rsg_2007/0050.md -> "50", aappo/0022b.md -> "22b"
    fname = path.split("/")[-1].replace(".md", "")
    m = re.match(r"^0*(\d+[a-z]?)$", fname)
    return m.group(1).lower() if m else None


def parse_target_ref(ref_str: str) -> tuple[str | None, str | None]:
    # Extract first "§ 26c Absatz 2" or "§ 12 Abs. 2"
    m = re.search(r"§\s*(\d+[a-z]?)(?:\s*(?:Absatz|Abs\.)\s*(\d+[a-z]?))?", ref_str)
    if not m:
        return None, None
    return m.group(1).lower(), (m.group(2).lower() if m.group(2) else None)


def main() -> None:
    candidates = []
    with open(FLAGS_CSV) as f:
        for row in csv.DictReader(f):
            if row.get("kind") != "law":
                continue
            cat = row["category"]
            slug = row["path"].split("/")[0]
            ref = row.get("reference", "")
            summ = row.get("summary", "")
            # Filter out obvious external statute refs
            if EXTERNAL_CUE_RE.search(ref) or EXTERNAL_CUE_RE.search(summ):
                continue
            if cat in {"Dead fines", "Fines citing a missing provision"}:
                candidates.append(row)
            elif cat == "References to missing paragraphs" and slug in MAJOR_SLUGS:
                candidates.append(row)

    # Deduplicate by (slug, source_para, target_p, target_abs) and pick top diverse batch
    seen = set()
    selected = []
    # Prioritize Dead fines first, then Fines citing missing provision, then Major missing paragraphs
    priority = {"Dead fines": 0, "Fines citing a missing provision": 1, "References to missing paragraphs": 2}
    candidates.sort(key=lambda r: (priority.get(r["category"], 9), 0 if r["path"].split("/")[0] in MAJOR_SLUGS else 1, r["path"]))

    for row in candidates:
        slug = row["path"].split("/")[0]
        src_p = parse_source_para(row["path"])
        tgt_p, tgt_abs = parse_target_ref(row["reference"])
        if not src_p or not tgt_p:
            continue
        key = (slug, src_p, tgt_p, tgt_abs)
        if key in seen:
            continue
        seen.add(key)
        selected.append((row, slug, src_p, tgt_p, tgt_abs))
        if len(selected) >= 18:
            break

    print(f"Selected {len(selected)} deduplicated high-priority candidates across {len({s[1] for s in selected})} statutes.")

    xml_cache: dict[str, tuple[dict, dict[str, dict]]] = {}
    verified_results = []

    for row, slug, src_p, tgt_p, tgt_abs in selected:
        if slug not in xml_cache:
            try:
                xml_cache[slug] = fetch_live_xml(slug)
            except Exception as e:
                verified_results.append({
                    "slug": slug, "category": row["category"], "path": row["path"],
                    "status": "FETCH_ERROR", "error": str(e),
                })
                continue

        meta_info, norms_by_p = xml_cache[slug]
        src_norm = norms_by_p.get(src_p)
        tgt_norm = norms_by_p.get(tgt_p)

        if not src_norm:
            status = "SOURCE_NOT_FOUND_IN_LIVE_XML"
        elif src_norm["is_repealed"]:
            status = "SOURCE_NOW_REPEALED"
        else:
            # Verify target paragraph still referenced in live source text
            cited_in_live = bool(re.search(rf"§\s*{re.escape(tgt_p)}\b", src_norm["text"], re.IGNORECASE))
            if not cited_in_live:
                status = "FIXED_IN_LIVE_XML"
            elif tgt_norm is None:
                status = "LIVE_CONFIRMED_TARGET_MISSING"
            elif tgt_norm["is_repealed"]:
                status = "LIVE_CONFIRMED_TARGET_REPEALED"
            elif tgt_abs and tgt_norm["absaetze"] and tgt_abs not in [a.lower() for a in tgt_norm["absaetze"]]:
                status = "LIVE_CONFIRMED_ABSATZ_MISSING"
            else:
                status = "TARGET_EXISTS_IN_LIVE_XML"

        # Extract focused snippet around the citation in live source norm
        src_snippet = ""
        if src_norm:
            m_pos = re.search(rf"§\s*{re.escape(tgt_p)}\b", src_norm["text"], re.IGNORECASE)
            if m_pos:
                a = max(0, m_pos.start() - 180)
                b = min(len(src_norm["text"]), m_pos.end() + 260)
                src_snippet = src_norm["text"][a:b]
            else:
                src_snippet = src_norm["text"][:400]

        verified_results.append({
            "slug": slug,
            "statute_title": meta_info["title"],
            "source_url": meta_info["source_url"],
            "http_last_modified": meta_info["http_last_modified"],
            "xml_sha256": meta_info["xml_sha256"],
            "category": row["category"],
            "flag_path": row["path"],
            "flag_reference": row["reference"],
            "source_paragraph": f"§ {src_p}",
            "target_paragraph": f"§ {tgt_p}" + (f" Abs. {tgt_abs}" if tgt_abs else ""),
            "live_status": status,
            "source_live_snippet": src_snippet,
            "target_live_info": {
                "exists": tgt_norm is not None,
                "is_repealed": tgt_norm["is_repealed"] if tgt_norm else None,
                "titel": tgt_norm["titel"] if tgt_norm else None,
                "absaetze": tgt_norm["absaetze"] if tgt_norm else None,
                "text_preview": tgt_norm["text"][:400] if tgt_norm else None,
            },
        })

    confirmed = [r for r in verified_results if r.get("live_status", "").startswith("LIVE_CONFIRMED_")]
    summary = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "total_checked": len(verified_results),
        "live_confirmed_count": len(confirmed),
        "status_breakdown": {
            st: sum(1 for r in verified_results if r.get("live_status") == st)
            for st in sorted({r.get("live_status", "ERR") for r in verified_results})
        },
        "confirmed_candidates": confirmed,
        "all_checked": verified_results,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(summary, indent=2, ensure_ascii=False))

    print("\n=== LIVE VERIFICATION SUMMARY ===")
    print("Status breakdown:", summary["status_breakdown"])
    for i, c in enumerate(confirmed, 1):
        print(f"\n[{i}] {c['slug']} ({c['statute_title'][:60]})")
        print(f"    {c['source_paragraph']} -> {c['target_paragraph']} | {c['live_status']} | {c['category']}")
        print(f"    Source: {c['source_live_snippet'][:220]}")
        print(f"    Target: exists={c['target_live_info']['exists']} repealed={c['target_live_info']['is_repealed']} absaetze={c['target_live_info']['absaetze']}")


if __name__ == "__main__":
    main()
