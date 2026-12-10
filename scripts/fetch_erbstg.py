#!/usr/bin/env python3
"""Fetch, pin (SHA-256), and parse the official ErbStG XML from gesetze-im-internet.de."""

from __future__ import annotations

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

URL = "https://www.gesetze-im-internet.de/erbstg_1974/xml.zip"
ROOT = Path(__file__).resolve().parent.parent
SNAP_DIR = ROOT / "data" / "snapshots" / "erbstg_1974"
PARSED_DIR = ROOT / "data" / "parsed"


def extract_text(elem: ET.Element | None) -> str:
    if elem is None:
        return ""
    return " ".join("".join(elem.itertext()).split())


def parse_absaetze(text_elem: ET.Element | None) -> list[dict]:
    if text_elem is None:
        return []
    absaetze: list[dict] = []
    for p in text_elem.findall(".//P"):
        txt = extract_text(p)
        if not txt:
            continue
        m = re.match(r"^\((\d+[a-z]?)\)\s*(.*)$", txt)
        if m:
            absaetze.append({"absatz": m.group(1), "text": m.group(2), "raw": txt})
        else:
            absaetze.append({"absatz": None, "text": txt, "raw": txt})
    return absaetze


def main() -> None:
    t0 = time.perf_counter()
    SNAP_DIR.mkdir(parents=True, exist_ok=True)
    PARSED_DIR.mkdir(parents=True, exist_ok=True)

    req = urllib.request.Request(URL, headers={"User-Agent": "lean-german-law/0.1"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        zip_bytes = resp.read()
        last_modified = resp.headers.get("Last-Modified")
        etag = resp.headers.get("ETag")

    zip_sha256 = hashlib.sha256(zip_bytes).hexdigest()
    (SNAP_DIR / "xml.zip").write_bytes(zip_bytes)

    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        xml_names = [n for n in zf.namelist() if n.endswith(".xml")]
        if not xml_names:
            raise RuntimeError(f"No XML file in {URL}: {zf.namelist()}")
        xml_name = xml_names[0]
        xml_bytes = zf.read(xml_name)

    xml_sha256 = hashlib.sha256(xml_bytes).hexdigest()
    (SNAP_DIR / xml_name).write_bytes(xml_bytes)

    root = ET.fromstring(xml_bytes)
    norms_out: list[dict] = []
    total_chars = 0
    total_absaetze = 0

    for idx, norm in enumerate(root.findall("norm")):
        meta = norm.find("metadaten")
        textdaten = norm.find("textdaten")
        enbez = extract_text(meta.find("enbez")) if meta is not None else ""
        titel = extract_text(meta.find("titel")) if meta is not None else ""
        jurabk = extract_text(meta.find("jurabk")) if meta is not None else ""
        gliederung = ""
        if meta is not None:
            ge = meta.find("gliederungseinheit")
            if ge is not None:
                gliederung = " — ".join(
                    x for x in [
                        extract_text(ge.find("gliederungsbez")),
                        extract_text(ge.find("gliederungstitel")),
                    ]
                    if x
                )
        text_elem = textdaten.find("text") if textdaten is not None else None
        fussnoten_elem = textdaten.find("fussnoten") if textdaten is not None else None
        full_text = extract_text(text_elem)
        fussnoten = extract_text(fussnoten_elem)
        absaetze = parse_absaetze(text_elem)
        has_table = text_elem is not None and text_elem.find(".//table") is not None

        total_chars += len(full_text)
        total_absaetze += len(absaetze)
        norms_out.append(
            {
                "index": idx,
                "jurabk": jurabk,
                "enbez": enbez,
                "titel": titel,
                "gliederung": gliederung,
                "has_table": has_table,
                "char_count": len(full_text),
                "absatz_count": len(absaetze),
                "absaetze": absaetze,
                "text": full_text,
                "fussnoten": fussnoten,
            }
        )

    elapsed = time.perf_counter() - t0
    manifest = {
        "statute": "ErbStG",
        "slug": "erbstg_1974",
        "source_url": URL,
        "fetched_at_utc": datetime.now(timezone.utc).isoformat(),
        "http_last_modified": last_modified,
        "http_etag": etag,
        "zip_bytes": len(zip_bytes),
        "zip_sha256": zip_sha256,
        "xml_filename": xml_name,
        "xml_bytes": len(xml_bytes),
        "xml_sha256": xml_sha256,
        "norm_count": len(norms_out),
        "paragraph_count": sum(1 for n in norms_out if n["enbez"].startswith("§")),
        "total_absaetze": total_absaetze,
        "total_text_chars": total_chars,
        "elapsed_seconds": round(elapsed, 3),
    }

    (SNAP_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    (PARSED_DIR / "erbstg_1974.json").write_text(
        json.dumps({"manifest": manifest, "norms": norms_out}, indent=2, ensure_ascii=False)
    )

    print(json.dumps(manifest, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
