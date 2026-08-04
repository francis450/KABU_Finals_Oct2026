"""
Extract plain text from every past-paper file (.doc / .docx / .pdf) in each
unit folder into <UNIT>/extracted/<name>.txt, for downstream LLM analysis.

Usage:
    python scripts/extract_text.py
    python scripts/extract_text.py --unit PHYS_120
"""
import argparse
import subprocess
import sys
from pathlib import Path

import docx2txt
import fitz  # pymupdf

UNITS = ["BIBL_120", "COMP_124", "COMS_120", "PHYS_120"]
SKIP_NAMES = {"manifest.json", "desktop.ini", "_review_needed.log"}


def extract_docx(path: Path) -> str:
    return docx2txt.process(str(path))


def extract_doc(path: Path) -> str:
    r = subprocess.run(
        ["antiword", str(path)], capture_output=True, timeout=30
    )
    if r.returncode != 0:
        raise RuntimeError(r.stderr.decode("utf-8", errors="replace"))
    return r.stdout.decode("utf-8", errors="replace")


def extract_pdf(path: Path) -> str:
    doc = fitz.open(str(path))
    try:
        return "\n\n".join(page.get_text() for page in doc)
    finally:
        doc.close()


EXTRACTORS = {".docx": extract_docx, ".doc": extract_doc, ".pdf": extract_pdf}


def run_unit(unit_dir: Path):
    if not unit_dir.exists():
        print(f"  {unit_dir.name}: folder not found, skipping")
        return
    out_dir = unit_dir / "extracted"
    out_dir.mkdir(exist_ok=True)

    raw_files = [
        p for p in unit_dir.iterdir()
        if p.is_file() and p.suffix.lower() in EXTRACTORS and p.name not in SKIP_NAMES
    ]

    errors = []
    ok = 0
    for path in sorted(raw_files):
        try:
            text = EXTRACTORS[path.suffix.lower()](path)
        except Exception as exc:  # noqa: BLE001 - log and continue past bad files
            errors.append(f"FAIL {path.suffix.lstrip('.')}: {path.name}\n  {exc}")
            continue
        text = text.strip()
        if not text:
            errors.append(f"EMPTY {path.suffix.lstrip('.')}: {path.name}")
            continue
        (out_dir / (path.stem + ".txt")).write_text(text, encoding="utf-8")
        ok += 1

    if errors:
        (out_dir / "_errors.log").write_text("\n".join(errors), encoding="utf-8")
    elif (out_dir / "_errors.log").exists():
        (out_dir / "_errors.log").unlink()

    print(f"  {unit_dir.name}: {ok} extracted, {len(errors)} failed/empty")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--unit", action="append", choices=UNITS)
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    for unit_code in args.unit or UNITS:
        run_unit(root / unit_code)


if __name__ == "__main__":
    sys.exit(main())
