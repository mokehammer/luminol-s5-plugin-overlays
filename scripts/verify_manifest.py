#!/usr/bin/env python3
"""Verify packaged source/artifact sizes and SHA-256 against manifest.json."""
from __future__ import annotations
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "__pycache__"}
MANIFEST_ONLY = {"manifest.json", "SHA256SUMS.txt"}

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main() -> int:
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    entries = {e["path"]: e for e in manifest["files"]}
    actual = set()
    for p in ROOT.rglob("*"):
        if not p.is_file() or any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts):
            continue
        rel = p.relative_to(ROOT).as_posix()
        if rel not in MANIFEST_ONLY:
            actual.add(rel)
    errors = []
    for rel in sorted(actual - set(entries)):
        errors.append(f"unlisted file: {rel}")
    for rel in sorted(set(entries) - actual):
        errors.append(f"missing file: {rel}")
    verified_bytes = 0
    for rel in sorted(actual & set(entries)):
        e = entries[rel]
        p = ROOT / rel
        if p.stat().st_size != e["size"]:
            errors.append(f"size mismatch: {rel}")
        elif sha256(p) != e["sha256"]:
            errors.append(f"sha256 mismatch: {rel}")
        else:
            verified_bytes += e["size"]
    if errors:
        print("FAIL")
        for e in errors:
            print("  " + e)
        return 1
    print(f"PASS: {len(entries)} payload files, {verified_bytes} bytes, all sizes and SHA-256 match")
    print(f"      schema={manifest['schema_version']} plugins={len(manifest['plugins'])} release={manifest['release']}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
