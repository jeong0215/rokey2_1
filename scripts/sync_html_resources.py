#!/usr/bin/env python3
"""Scan html모음집/*.html and sync html모음집/resources.json.

- Keeps existing metadata (category, description, tags, title) for known paths.
- Adds new HTML files with inferred title/category/default description.
- Removes entries whose files no longer exist.
- Sorts by category then title.

Usage:
  python3 scripts/sync_html_resources.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML_DIR = ROOT / "html모음집"
RESOURCES = HTML_DIR / "resources.json"

CATEGORY_RULES = [
    ("AI 개론 스터디", ["01_", "02_", "03_", "vla", "yolo", "의사결정", "키워드", "트리"]),
    ("ROS2", ["ros2", "r2r"]),
    ("Git/GitHub", ["github", "git_"]),
    ("실습/참고", ["cheat", "quiz", "practice"]),
]


def read_title(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"<title>(.*?)</title>", text, re.IGNORECASE | re.DOTALL)
    if m:
        title = re.sub(r"\s+", " ", m.group(1)).strip()
        if title:
            return title
    return path.stem


def infer_category(name: str, title: str) -> str:
    hay = f"{name} {title}".lower()
    for category, keywords in CATEGORY_RULES:
        if any(k.lower() in hay for k in keywords):
            return category
    return "기타"


def default_description(title: str) -> str:
    return f"{title} 학습 자료."


def load_existing() -> dict[str, dict]:
    if not RESOURCES.exists():
        return {}
    data = json.loads(RESOURCES.read_text(encoding="utf-8"))
    out = {}
    for item in data:
        if isinstance(item, dict) and item.get("path"):
            out[item["path"]] = item
    return out


def main() -> None:
    existing = load_existing()
    items = []
    for path in sorted(HTML_DIR.glob("*.html")):
        rel = f"html모음집/{path.name}"
        title = read_title(path)
        prev = existing.get(rel, {})
        item = {
            "category": prev.get("category") or infer_category(path.name, title),
            "title": prev.get("title") or title,
            "path": rel,
            "description": prev.get("description") or default_description(title),
            "tags": prev.get("tags") if isinstance(prev.get("tags"), list) and prev.get("tags") else [],
        }
        # Keep any extra fields from previous entry.
        for k, v in prev.items():
            if k not in item:
                item[k] = v
        items.append(item)

    # Keep stable category order preference.
    cat_order = ["AI 개론 스터디", "ROS2", "Git/GitHub", "실습/참고", "기타"]
    def sort_key(it: dict):
        cat = it.get("category", "기타")
        cat_idx = cat_order.index(cat) if cat in cat_order else len(cat_order)
        return (cat_idx, it.get("title", "").lower())

    items.sort(key=sort_key)
    RESOURCES.write_text(json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"synced {len(items)} items -> {RESOURCES}")


if __name__ == "__main__":
    main()
