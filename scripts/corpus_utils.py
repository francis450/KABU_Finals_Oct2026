"""Shared helpers for loading scraped-paper text + manifests into a labelled
corpus, used by both the local-Ollama and Claude-API revision-guide builders.
"""
import json
import shutil
from datetime import datetime
from pathlib import Path

UNITS = ["BIBL_120", "COMP_124", "COMS_120", "PHYS_120"]


def load_papers(unit_dir: Path):
    manifest_path = unit_dir / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    extracted_dir = unit_dir / "extracted"

    papers = []
    for book_id, meta in manifest.items():
        txt_path = extracted_dir / (Path(meta["saved_as"]).stem + ".txt")
        if not txt_path.exists():
            continue
        text = txt_path.read_text(encoding="utf-8", errors="replace").strip()
        if not text:
            continue
        papers.append({
            "book_id": int(book_id),
            "title": meta.get("title", ""),
            "released": meta.get("released", ""),
            "text": text,
        })
    papers.sort(key=lambda p: p["book_id"])
    return papers


def build_corpus(papers):
    blocks = []
    for i, p in enumerate(papers, start=1):
        p["label"] = f"P{i}"
        header = f"=== {p['label']} | book id {p['book_id']} | {p['released'] or 'release date unknown'} | {p['title']} ==="
        blocks.append(f"{header}\n{p['text']}")
    return "\n\n".join(blocks)


def backup_old_guide(guides_dir: Path, unit_code: str):
    old = guides_dir / f"{unit_code}_Revision_Guide.md"
    if not old.exists():
        return
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_dir = guides_dir / f"_backup_{stamp}"
    backup_dir.mkdir(exist_ok=True)
    shutil.move(str(old), str(backup_dir / old.name))
