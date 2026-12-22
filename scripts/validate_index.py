#!/usr/bin/env python3
"""Validates index.json, pack manifests, relative paths, file sizes, and SHA-1 digests."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def sha1_file(path: Path) -> str:
    h = hashlib.sha1()
    with path.open("rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def check_rel(rel: str, label: str) -> Path:
    if not rel or rel.startswith("/") or ".." in rel.replace("\\", "/").split("/"):
        raise ValueError(f"Unsafe relative path for {label}: {rel!r}")
    p = (ROOT / rel).resolve()
    if ROOT not in p.parents and p != ROOT:
        raise ValueError(f"Path escapes repository root for {label}: {rel!r}")
    if not p.exists():
        raise FileNotFoundError(f"Missing file for {label}: {rel}")
    return p


def main() -> int:
    index_path = ROOT / "index.json"
    data = json.loads(index_path.read_text(encoding="utf-8"))
    assert data.get("schemaVersion") == 1, "schemaVersion must be 1"
    categories = data.get("categories")
    assert isinstance(categories, list) and categories, "categories must be a non-empty array"

    seen_cat_ids: set[str] = set()
    total_items = 0
    for cat in categories:
        cid = cat["id"]
        assert cid and cid not in seen_cat_ids, f"Duplicate/empty category id: {cid!r}"
        seen_cat_ids.add(cid)
        cat_dir = check_rel(cat["path"], f"category:{cid}")
        assert cat_dir.is_dir(), f"Category path is not a directory: {cat['path']}"
        for meta_name in ("pack_meta.json", "wallpaper_config.json"):
            mf = cat_dir / meta_name
            assert mf.is_file(), f"Missing {meta_name} in {cat['path']}"
            json.loads(mf.read_text(encoding="utf-8"))

        seen_keys: set[str] = set()
        for item in cat.get("items", []):
            key = item["key"]
            assert key and key not in seen_keys, f"Duplicate/empty key {key!r} in {cid}"
            seen_keys.add(key)
            vid = check_rel(item["video"], f"{cid}:{key}:video")
            prev = check_rel(item["preview"], f"{cid}:{key}:preview")
            assert vid.is_file() and prev.is_file()
            actual_size = vid.stat().st_size
            assert actual_size == item["sizeBytes"], (
                f"Size mismatch for {item['video']}: index={item['sizeBytes']} actual={actual_size}"
            )
            actual_sha1 = sha1_file(vid)
            assert actual_sha1 == item["sha1"], (
                f"SHA-1 mismatch for {item['video']}: index={item['sha1']} actual={actual_sha1}"
            )
            total_items += 1

    print(f"OK: validated {len(categories)} categories, {total_items} wallpapers.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
