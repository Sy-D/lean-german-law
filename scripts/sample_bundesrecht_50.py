#!/usr/bin/env python3
"""
Empirical 50-statute random sample scan across gesetze-im-internet.de (gii-toc.xml).
Measures:
- Real share of formalizable (computational / mixed) norms across German federal law
- Real citation density (internal vs external)
- Real download/parse/audit speed
- Calibrated extrapolation for all 6,153 federal statutes & ordinances
"""

from __future__ import annotations

import concurrent.futures
import io
import json
import random
import re
import time
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path

from layer1_audit import CITE_RE, EXTERNAL_STATUTES, classify_norm

ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = ROOT / "reports" / "bundesrecht_50_sample.json"
TOC_URL = "https://www.gesetze-im-internet.de/gii-toc.xml"
SAMPLE_SIZE = 50
SEED = 20261210


def extract_text(elem: ET.Element | None) -> str:
    if elem is None:
        return ""
    return " ".join("".join(elem.itertext()).split())


def analyze_one(item: tuple[str, str]) -> dict:
    title, url = item
    url_https = url.replace("http://", "https://", 1)
    t0 = time.perf_counter()
    last_err = None
    for attempt in range(3):
        try:
            time.sleep(0.15 * (attempt + 1))
            req = urllib.request.Request(url_https, headers={"User-Agent": "lean-german-law/0.1"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                zbytes = resp.read()
            with zipfile.ZipFile(io.BytesIO(zbytes)) as zf:
                xml_name = [n for n in zf.namelist() if n.endswith(".xml")][0]
                xbytes = zf.read(xml_name)
            root = ET.fromstring(xbytes)
            last_err = None
            break
        except Exception as e:
            last_err = str(e)
            time.sleep(0.6 * (attempt + 1))
    if last_err is not None:
        return {"title": title, "url": url_https, "error": last_err}

    cats = Counter()
    total_chars = 0
    total_absaetze = 0
    active_paras = 0
    formalizable_paras = 0
    formalizable_abs = 0
    total_para_abs = 0
    cites_total = 0
    cites_ext = 0
    valid_paras: set[str] = set()
    repealed_paras: set[str] = set()
    norms_parsed = []

    for norm in root.findall("norm"):
        meta = norm.find("metadaten")
        textdaten = norm.find("textdaten")
        enbez = extract_text(meta.find("enbez")) if meta is not None else ""
        titel = extract_text(meta.find("titel")) if meta is not None else ""
        text_elem = textdaten.find("text") if textdaten is not None else None
        full_text = extract_text(text_elem)
        abs_count = len(text_elem.findall(".//P")) if text_elem is not None else 0
        rec = {"enbez": enbez, "titel": titel, "text": full_text, "absatz_count": abs_count}
        norms_parsed.append(rec)

        cat = classify_norm(rec)
        cats[cat] += 1
        total_chars += len(full_text)
        total_absaetze += abs_count

        m = re.match(r"^(?:§|Art\.?)\s*(\d+[a-z]?)$", enbez.strip())
        if m:
            pnum = m.group(1)
            valid_paras.add(pnum)
            if cat == "repealed":
                repealed_paras.add(pnum)
            else:
                active_paras += 1
                total_para_abs += abs_count
                if cat in {"computational", "mixed_computational"}:
                    formalizable_paras += 1
                    formalizable_abs += abs_count

    repealed_ref_hits = 0
    for rec in norms_parsed:
        if rec["enbez"].lower().startswith("inhalts"):
            continue
        txt = rec["text"]
        for m in CITE_RE.finditer(txt):
            cites_total += 1
            ext1, ext2 = m.group(6), m.group(7)
            ext = ext2 or (ext1 if ext1 in EXTERNAL_STATUTES else None)
            after = txt[m.end() : m.end() + 45]
            if not ext:
                for stat in EXTERNAL_STATUTES:
                    if re.search(rf"\b{re.escape(stat)}\b", after):
                        ext = stat
                        break
            if ext:
                cites_ext += 1
            else:
                if m.group(2) in repealed_paras and "in der Fassung" not in after:
                    repealed_ref_hits += 1

    return {
        "title": title,
        "url": url_https,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "xml_bytes": len(xbytes),
        "norm_count": len(norms_parsed),
        "active_paras": active_paras,
        "repealed_paras": len(repealed_paras),
        "formalizable_paras": formalizable_paras,
        "total_para_absaetze": total_para_abs,
        "formalizable_absaetze": formalizable_abs,
        "total_chars": total_chars,
        "citations_total": cites_total,
        "citations_external": cites_ext,
        "repealed_ref_hits": repealed_ref_hits,
        "categories": dict(cats),
    }


def main() -> None:
    t0 = time.perf_counter()
    data = urllib.request.urlopen(TOC_URL, timeout=20).read()
    root = ET.fromstring(data)
    all_items = [(it.findtext("title") or "", it.findtext("link") or "") for it in root.findall("item")]
    total_corpus_statutes = len(all_items)

    rng = random.Random(SEED)
    sample = rng.sample(all_items, SAMPLE_SIZE)

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
        for res in ex.map(analyze_one, sample):
            results.append(res)

    ok = [r for r in results if "error" not in r]
    errs = [r for r in results if "error" in r]

    sum_active = sum(r["active_paras"] for r in ok)
    sum_form = sum(r["formalizable_paras"] for r in ok)
    sum_abs = sum(r["total_para_absaetze"] for r in ok)
    sum_form_abs = sum(r["formalizable_absaetze"] for r in ok)
    sum_chars = sum(r["total_chars"] for r in ok)
    sum_cites = sum(r["citations_total"] for r in ok)
    sum_rep_hits = sum(r["repealed_ref_hits"] for r in ok)
    sum_xml_bytes = sum(r["xml_bytes"] for r in ok)

    scale = total_corpus_statutes / max(1, len(ok))
    elapsed_total = round(time.perf_counter() - t0, 2)

    summary = {
        "seed": SEED,
        "corpus_total_statutes": total_corpus_statutes,
        "sample_requested": SAMPLE_SIZE,
        "sample_succeeded": len(ok),
        "sample_errors": len(errs),
        "wall_clock_seconds": elapsed_total,
        "sample_totals": {
            "active_paragraphs": sum_active,
            "formalizable_paragraphs": sum_form,
            "formalizable_paragraph_pct": round(100 * sum_form / max(1, sum_active), 1),
            "total_paragraph_absaetze": sum_abs,
            "formalizable_absaetze": sum_form_abs,
            "formalizable_absatz_pct": round(100 * sum_form_abs / max(1, sum_abs), 1),
            "total_chars": sum_chars,
            "total_xml_mb": round(sum_xml_bytes / (1024 * 1024), 2),
            "citations_total": sum_cites,
            "repealed_ref_candidates": sum_rep_hits,
        },
        "extrapolated_full_bundesrecht": {
            "estimated_active_paragraphs": round(sum_active * scale),
            "estimated_formalizable_paragraphs": round(sum_form * scale),
            "estimated_formalizable_absaetze": round(sum_form_abs * scale),
            "estimated_total_xml_mb": round((sum_xml_bytes * scale) / (1024 * 1024), 1),
            "estimated_citations_total": round(sum_cites * scale),
            "estimated_repealed_ref_candidates": round(sum_rep_hits * scale),
            "estimated_layer1_download_and_audit_minutes_2_workers": round((elapsed_total * scale) / 60, 1),
        },
        "top_formalizable_in_sample": sorted(
            ok, key=lambda r: r["formalizable_paras"], reverse=True
        )[:8],
        "errors": errs,
        "sample_details": ok,
    }

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps({k: v for k, v in summary.items() if k != "sample_details"}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
