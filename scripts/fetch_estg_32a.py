#!/usr/bin/env python3
"""Fetch, pin (SHA-256), and inspect § 32a EStG from gesetze-im-internet.de."""

from __future__ import annotations

import hashlib
import io
import json
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime, timezone
from pathlib import Path

URL = "https://www.gesetze-im-internet.de/estg/xml.zip"
ROOT = Path(__file__).resolve().parent.parent
SNAP_DIR = ROOT / "data" / "snapshots" / "estg"


def extract_text(elem: ET.Element | None) -> str:
    if elem is None:
        return ""
    return " ".join("".join(elem.itertext()).split())


def main() -> None:
    SNAP_DIR.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(URL, headers={"User-Agent": "lean-german-law/0.1"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        zip_bytes = resp.read()
        last_modified = resp.headers.get("Last-Modified")

    (SNAP_DIR / "xml.zip").write_bytes(zip_bytes)
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        xml_name = [n for n in zf.namelist() if n.endswith(".xml")][0]
        xml_bytes = zf.read(xml_name)
    (SNAP_DIR / xml_name).write_bytes(xml_bytes)

    root = ET.fromstring(xml_bytes)
    manifest = {
        "statute": "EStG",
        "source_url": URL,
        "fetched_at_utc": datetime.now(timezone.utc).isoformat(),
        "http_last_modified": last_modified,
        "zip_sha256": hashlib.sha256(zip_bytes).hexdigest(),
        "xml_filename": xml_name,
        "xml_sha256": hashlib.sha256(xml_bytes).hexdigest(),
        "norm_count": len(root.findall("norm")),
    }
    (SNAP_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    print(json.dumps(manifest, indent=2))

    for norm in root.findall("norm"):
        meta = norm.find("metadaten")
        enbez = extract_text(meta.find("enbez")) if meta is not None else ""
        if enbez.strip() == "§ 32a":
            textdaten = norm.find("textdaten")
            txt = extract_text(textdaten.find("text"))
            (SNAP_DIR / "paragraph_32a.txt").write_text(txt)
            print("\n=== § 32a EStG (Official XML) ===")
            print(txt)
            break


if __name__ == "__main__":
    main()
