#!/usr/bin/env python3
"""Fetch, pin (SHA-256), and parse § 34 GKG and Anlage 2 (Gebührentabelle) from gesetze-im-internet.de."""

from __future__ import annotations

import hashlib
import io
import json
import re
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime, timezone
from pathlib import Path

URL = "https://www.gesetze-im-internet.de/gkg_2004/xml.zip"
ROOT = Path(__file__).resolve().parent.parent
SNAP_DIR = ROOT / "data" / "snapshots" / "gkg_2004"
OUT_JSON = ROOT / "data" / "parsed" / "gkg_34_anlage2.json"


def extract_text(elem: ET.Element | None) -> str:
    if elem is None:
        return ""
    return " ".join("".join(elem.itertext()).split())


def parse_euro_to_cents(s: str) -> int | None:
    """Parse German Euro string like '500 000' or '3 936,00' or '38,00' into integer cents."""
    cleaned = s.replace(" ", "").replace("\u00a0", "").replace(".", "").strip()
    m = re.match(r"^(\d+)(?:,(\d{1,2}))?$", cleaned)
    if not m:
        return None
    euros = int(m.group(1))
    cents = int(m.group(2).ljust(2, "0")) if m.group(2) else 0
    return euros * 100 + cents


def main() -> None:
    SNAP_DIR.mkdir(parents=True, exist_ok=True)
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)

    req = urllib.request.Request(URL, headers={"User-Agent": "lean-german-law/0.1"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        zbytes = resp.read()
        last_mod = resp.headers.get("Last-Modified")

    (SNAP_DIR / "xml.zip").write_bytes(zbytes)
    with zipfile.ZipFile(io.BytesIO(zbytes)) as zf:
        xml_name = [n for n in zf.namelist() if n.endswith(".xml")][0]
        xbytes = zf.read(xml_name)
    (SNAP_DIR / xml_name).write_bytes(xbytes)
    xml_sha = hashlib.sha256(xbytes).hexdigest()

    root = ET.fromstring(xbytes)
    sec34_text = ""
    sec71_text = ""
    anlage2_rows: list[dict] = []

    for norm in root.findall("norm"):
        meta = norm.find("metadaten")
        textdaten = norm.find("textdaten")
        if meta is None or textdaten is None:
            continue
        enbez = extract_text(meta.find("enbez")).strip()
        text_elem = textdaten.find("text")
        if enbez == "§ 34":
            sec34_text = extract_text(text_elem)
        elif enbez == "§ 71":
            sec71_text = extract_text(text_elem)
        elif enbez.startswith("Anlage 2"):
            for row in text_elem.findall(".//row"):
                entries = [extract_text(e) for e in row.findall("entry")]
                non_empty = [e for e in entries if e]
                for i in range(0, len(non_empty) - 1, 2):
                    v_cents = parse_euro_to_cents(non_empty[i])
                    fee_cents = parse_euro_to_cents(non_empty[i + 1])
                    if v_cents is not None and fee_cents is not None:
                        anlage2_rows.append({
                            "streitwert_bis_euro": v_cents // 100,
                            "gebuehr_cent": fee_cents,
                            "raw": [non_empty[i], non_empty[i + 1]],
                        })
            anlage2_rows.sort(key=lambda r: r["streitwert_bis_euro"])

    out = {
        "statute": "GKG",
        "source_url": URL,
        "http_last_modified": last_mod,
        "fetched_at_utc": datetime.now(timezone.utc).isoformat(),
        "xml_filename": xml_name,
        "xml_sha256": xml_sha,
        "sec34_text": sec34_text,
        "sec71_text": sec71_text,
        "anlage2_row_count": len(anlage2_rows),
        "anlage2_rows": anlage2_rows,
    }
    OUT_JSON.write_text(json.dumps(out, indent=2, ensure_ascii=False))
    print(f"GKG XML SHA-256: {xml_sha[:16]}... | Last-Modified: {last_mod}")
    print(f"Anlage 2 rows parsed: {len(anlage2_rows)}")
    print("\n=== § 34 GKG ===")
    print(sec34_text)
    print("\n=== First 5 & Last 5 Anlage 2 rows ===")
    for r in anlage2_rows[:5] + anlage2_rows[-5:]:
        print(" ", r)


if __name__ == "__main__":
    main()
