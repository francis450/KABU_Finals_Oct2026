"""
Build a "most common to least common question" revision guide per unit,
using a locally-hosted Ollama model over the freshly scraped + extracted
past papers.

Scope (deliberately): papers-used list, exam structure summary, and a
ranked topic-frequency table/archetype list. This does NOT attempt worked
numeric solutions or error-catching on printed papers -- that requires
verification a small local model can't reliably provide.

Usage:
    python scripts/build_revision_guides.py
    python scripts/build_revision_guides.py --unit PHYS_120 --model llama3.1:8b
"""
import argparse
import json
import re
import sys
import time
from pathlib import Path

import requests

from corpus_utils import UNITS, backup_old_guide, build_corpus, load_papers

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_MAX_CTX = {
    "qwen3:14b": 40960,
    "qwen3:8b": 40960,
    "qwen2.5:14b-instruct-q4_K_M": 32768,
    "qwen2.5:7b-instruct-q4_K_M": 32768,
    "llama3.1:8b": 131072,
}
UNIT_TITLES = {
    "BIBL_120": "BIBL 120 - New Testament Survey",
    "COMP_124": "COMP 124 - Fundamentals of Database Management Systems",
    "COMS_120": "COMS 120 - Communication Skills 2",
    "PHYS_120": "PHYS 120 - Basic Electronics",
}

STYLE_EXAMPLE = """# PHYS 120 — Basic Electronics — Exam-Focused Revision Guide
Kabarak University · Compiled from N past papers

---

## 0. Papers used (source list)

| # | Sitting | Book ID |
|---|---|---|
| P1 | 2021 | id501 |
| P2 | 2022 | id7295 |

---

## 1. Exam structure

- **Time:** 2 hours.
- **Total: 100 marks.**
- **Section A (compulsory):** ... describe briefly based on what the papers show.
- **Section B (choice):** ... describe briefly based on what the papers show.

---

## 2. Topic frequency analysis

| Archetype | Papers hit | Freq | Band |
|---|---|---|---|
| Example recurring question/topic, described concretely | P1,P2 | 2/2 | **Guaranteed** |

Bands: **Guaranteed** (appears in most papers), **High-freq**, **Occasional**, **Rare** (1 paper only).

---

## 3. Ranked archetypes

### GUARANTEED
1. ...

### HIGH-FREQUENCY
...

### OCCASIONAL / RARE
...
"""

SYSTEM_PROMPT = """You are helping a university student revise for a retake exam by analysing their unit's past exam papers.

You will be given the FULL TEXT of every past paper for one unit, each one labelled with a paper ID (P1, P2, ...), its book ID, and its release date if known.

Your job: produce ONLY sections 0-3 of a revision guide, in the exact markdown structure shown in the style example below (structure and tone only -- the example's actual content is from a different unit and must not be copied or reused).

Rules:
- Base every claim ONLY on the text actually provided. Do not invent marks, dates, or paper counts.
- Identify recurring/repeated exam questions or topics across the papers (paraphrases and near-verbatim repeats count as the same archetype). Count, for each archetype, exactly how many distinct papers (by P-number) contain it.
- Band each archetype by how many papers it appears in: Guaranteed (appears in most papers), High-frequency, Occasional, Rare (only 1 paper).
- Do NOT attempt worked numeric solutions, formulas, or claims about errors on the papers -- only identify and rank topics/questions. That is out of scope for this pass.
- If the extracted text looks garbled/incomplete for some papers (OCR/table artifacts), note it briefly rather than guessing.
- Output must be a single, complete, well-formed markdown document. No preamble, no meta-commentary about being an AI, just the document.

Style example (structure only, unrelated content, ignore its Physics-specific details):

""" + STYLE_EXAMPLE


def estimate_tokens(text: str) -> int:
    return len(text) // 4


def call_ollama(model: str, corpus: str, num_ctx: int) -> str:
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": corpus},
        ],
        "stream": True,
        "think": True,
        "options": {"num_ctx": num_ctx, "temperature": 0.2},
    }
    chunks = []
    thinking_chars = 0
    start = time.time()
    with requests.post(OLLAMA_URL, json=payload, stream=True, timeout=3600) as r:
        r.raise_for_status()
        for line in r.iter_lines():
            if not line:
                continue
            data = json.loads(line)
            msg = data.get("message", {})
            thinking_chars += len(msg.get("thinking", "") or "")
            content = msg.get("content", "")
            if content:
                chunks.append(content)
                if len(chunks) % 40 == 0:
                    print(".", end="", flush=True)
            elif thinking_chars and thinking_chars % 2000 < 50:
                print("t", end="", flush=True)
            if data.get("done"):
                break
    print(f" ({time.time() - start:.0f}s, {thinking_chars} thinking chars)")
    text = "".join(chunks)
    # safety net in case the model emits raw <think> tags inline instead of
    # using the structured "thinking" field
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()
    return text


def run_unit(root: Path, unit_code: str, model: str):
    unit_dir = root / unit_code
    papers = load_papers(unit_dir)
    if not papers:
        print(f"  {unit_code}: no extracted papers found, skipping")
        return

    corpus = build_corpus(papers)
    input_tokens = estimate_tokens(corpus) + estimate_tokens(SYSTEM_PROMPT)
    model_max_ctx = MODEL_MAX_CTX.get(model, 131072)
    # thinking models need extra headroom for reasoning tokens before the answer
    output_headroom = 16000 if "qwen3" in model else 10000
    num_ctx = max(8192, min(model_max_ctx, ((input_tokens + output_headroom) // 4096 + 1) * 4096))

    print(f"  {unit_code}: {len(papers)} papers, ~{input_tokens} input tokens, num_ctx={num_ctx}")
    guide_md = call_ollama(model, corpus, num_ctx)

    guides_dir = root / "revision_guides"
    guides_dir.mkdir(exist_ok=True)
    backup_old_guide(guides_dir, unit_code)
    out_path = guides_dir / f"{unit_code}_Revision_Guide.md"
    out_path.write_text(guide_md, encoding="utf-8")
    print(f"    -> wrote {out_path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--unit", action="append", choices=UNITS)
    parser.add_argument("--model", default="llama3.1:8b")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    for unit_code in args.unit or UNITS:
        print(f"Building guide for {unit_code}...")
        run_unit(root, unit_code, args.model)


if __name__ == "__main__":
    sys.exit(main())
