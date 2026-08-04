"""
Scrape past papers for specific units from pastpapers.kabarak.ac.ke (Calibre-Web).

Usage:
    python scripts/scrape_pastpapers.py --dry-run
    python scripts/scrape_pastpapers.py --clean
    python scripts/scrape_pastpapers.py --unit PHYS_120 --unit BIBL_120 --clean

Requires KABU_USERNAME / KABU_PASSWORD in a local .env file (see .env.example).
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import urljoin

import truststore

truststore.inject_into_ssl()  # use the OS trust store: the server doesn't send
# its intermediate CA cert, and Windows already trusts/caches it, unlike certifi

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

BASE_URL = "https://pastpapers.kabarak.ac.ke"
LOGIN_URL = f"{BASE_URL}/login"
SEARCH_URL = f"{BASE_URL}/search"

UNITS = {
    "BIBL_120": "bibl 120",
    "COMP_124": "comp 124",
    "COMS_120": "coms 120",
    "PHYS_120": "phys 120",
}

TITLE_PATTERNS = {
    code: re.compile(rf"\b{code[:4]}\s*{code[5:]}(?!\d)", re.I) for code in UNITS
}

PREFERRED_FORMATS = ["DOCX", "DOC", "PDF"]
MAX_PAGES = 20
REQUEST_DELAY_S = 0.5


def sanitize(name: str, maxlen: int = 120) -> str:
    name = re.sub(r'[<>:"/\\|?*]', "_", name).strip()
    name = re.sub(r"\s+", " ", name)
    return name[:maxlen]


def login(session: requests.Session, username: str, password: str) -> None:
    r = session.get(LOGIN_URL, timeout=20)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    token_input = soup.find("input", {"name": "csrf_token"})
    payload = {
        "next": "/",
        "username": username,
        "password": password,
        "remember_me": "on",
        "submit": "Login",
    }
    if token_input and token_input.get("value"):
        payload["csrf_token"] = token_input["value"]
    r = session.post(LOGIN_URL, data=payload, timeout=20)
    r.raise_for_status()
    lower = r.text.lower()
    if "logged in as" not in lower and "/logout" not in lower:
        raise RuntimeError(
            "Login failed. Check KABU_USERNAME/KABU_PASSWORD in .env, "
            "or the site's login form may have changed."
        )


def iter_search_result_ids(session: requests.Session, query: str):
    seen = set()
    page = 1
    while page <= MAX_PAGES:
        params = {"query": query}
        if page > 1:
            params["page"] = page
        r = session.get(SEARCH_URL, params=params, timeout=20)
        r.raise_for_status()
        ids = list(dict.fromkeys(re.findall(r"/book/(\d+)", r.text)))
        new_ids = [i for i in ids if i not in seen]
        if not new_ids:
            break
        for bid in new_ids:
            seen.add(bid)
            yield bid
        page += 1
        time.sleep(REQUEST_DELAY_S)


def parse_book(session: requests.Session, book_id: str):
    r = session.get(f"{BASE_URL}/book/{book_id}", timeout=20)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    title_tag = soup.find(["h2", "h1"])
    title = title_tag.get_text(strip=True) if title_tag else f"book_{book_id}"

    downloads = {}
    for a in soup.find_all("a", href=re.compile(rf"/download/{book_id}/")):
        m = re.search(r"/download/\d+/([A-Za-z0-9]+)/", a["href"])
        if m:
            downloads[m.group(1).upper()] = urljoin(BASE_URL, a["href"])

    released_match = re.search(r"Released[^<\"]{0,30}", r.text, re.I)
    released = released_match.group(0).strip() if released_match else ""
    return title, downloads, released


def backup_unit_folder(unit_dir: Path) -> None:
    if not unit_dir.exists():
        return
    existing = [
        p for p in unit_dir.iterdir()
        if p.name != "extracted" and not p.name.startswith("_backup_")
    ]
    if not existing:
        return
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_dir = unit_dir / f"_backup_{stamp}"
    backup_dir.mkdir(parents=True, exist_ok=True)
    for p in existing:
        shutil.move(str(p), str(backup_dir / p.name))
    print(f"    backed up {len(existing)} existing item(s) -> {backup_dir.name}/")


def run_unit(session, unit_code, query, root: Path, clean: bool, dry_run: bool):
    unit_dir = root / unit_code
    unit_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = unit_dir / "manifest.json"

    if clean and not dry_run:
        backup_unit_folder(unit_dir)
        manifest = {}
    elif manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    else:
        manifest = {}

    seen_hashes = {entry["sha256"] for entry in manifest.values()}
    pattern = TITLE_PATTERNS[unit_code]
    review = []
    downloaded = 0
    skipped_dupe = 0
    already_have = 0

    for book_id in iter_search_result_ids(session, query):
        if book_id in manifest:
            already_have += 1
            continue
        title, downloads, released = parse_book(session, book_id)
        if not pattern.search(title):
            review.append((book_id, f"{title}  [title doesn't match unit pattern]"))
            continue
        if not downloads:
            review.append((book_id, f"{title}  [no downloadable format found]"))
            continue

        fmt = next((f for f in PREFERRED_FORMATS if f in downloads), next(iter(downloads)))
        url = downloads[fmt]

        if dry_run:
            print(f"    [dry-run] #{book_id} '{title}' ({fmt}) {released}")
            continue

        r = session.get(url, timeout=60)
        r.raise_for_status()
        content = r.content
        sha256 = hashlib.sha256(content).hexdigest()
        if sha256 in seen_hashes:
            skipped_dupe += 1
            continue

        fname = sanitize(f"{unit_code}_{title}_id{book_id}") + f".{fmt.lower()}"
        (unit_dir / fname).write_bytes(content)
        manifest[book_id] = {
            "title": title,
            "format": fmt,
            "sha256": sha256,
            "saved_as": fname,
            "source_url": url,
            "released": released,
            "downloaded_at": datetime.now().isoformat(timespec="seconds"),
        }
        seen_hashes.add(sha256)
        downloaded += 1
        time.sleep(REQUEST_DELAY_S)

    if not dry_run:
        manifest_path.write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
        )

    print(
        f"  {unit_code}: {downloaded} new, {already_have} already had, "
        f"{skipped_dupe} duplicate content skipped, {len(review)} need review"
    )
    if review:
        review_path = unit_dir / "_review_needed.log"
        review_path.write_text(
            "\n".join(f"#{bid}: {t}" for bid, t in review), encoding="utf-8"
        )
        print(f"    -> see {review_path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--unit", action="append", choices=list(UNITS),
        help="Limit to specific unit(s); repeatable. Default: all four.",
    )
    parser.add_argument(
        "--clean", action="store_true",
        help="Back up existing files for the unit and rebuild its manifest from scratch.",
    )
    parser.add_argument(
        "--dry-run", action="store_true",
        help="List what would be downloaded without saving or backing up anything.",
    )
    args = parser.parse_args()

    load_dotenv()
    username = os.environ.get("KABU_USERNAME")
    password = os.environ.get("KABU_PASSWORD")
    if not username or not password:
        sys.exit("Set KABU_USERNAME and KABU_PASSWORD in a local .env file (see .env.example).")

    root = Path(__file__).resolve().parent.parent
    session = requests.Session()
    session.headers["User-Agent"] = "Mozilla/5.0 (compatible; kabu-pastpapers-scraper/1.0)"

    login(session, username, password)
    print("Logged in.")

    for unit_code in args.unit or list(UNITS):
        print(f"Scraping {unit_code} (query: '{UNITS[unit_code]}')...")
        run_unit(session, unit_code, UNITS[unit_code], root, args.clean, args.dry_run)


if __name__ == "__main__":
    main()
