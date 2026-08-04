"""
Build a full exam-prep revision guide per unit using the Claude API over the
freshly scraped + extracted past papers.

Unlike the local-Ollama pipeline (build_revision_guides.py), this targets the
full depth of the original hand-built guides: papers list, exam structure,
topic frequency analysis, ranked archetypes, worked numeric solutions with
error-flagging, model theory answers, and a week-by-week study plan.

Requires ANTHROPIC_API_KEY in a local .env file.

Usage:
    python scripts/build_revision_guides_claude.py
    python scripts/build_revision_guides_claude.py --unit PHYS_120
"""
import argparse
import os
import sys
import time
from datetime import date
from pathlib import Path

import anthropic
from dotenv import load_dotenv

from corpus_utils import UNITS, backup_old_guide, build_corpus, load_papers

MODEL = "claude-opus-5"
FINALS_MONTH = "mid-October 2026"

STYLE_EXAMPLE_PATH = Path(__file__).resolve().parent.parent / "revision_guides" / "_style_example_PHYS_120.md"

SYSTEM_PROMPT_TEMPLATE = """You are helping a Kabarak University student revise for a RETAKE exam ({finals_month}) by analysing every past paper you can find for one unit.

You will be given the FULL TEXT of every past paper for this unit, each one labelled with a paper ID (P1, P2, ...) in chronological order (oldest first), its book ID, and its release date if known. Today's date is {today}.

Produce a complete, self-contained markdown revision guide with these sections, matching the depth and rigor of the style example below (structure and rigor only -- the example's actual content is from a different unit's papers and must never be copied or reused):

0. Papers used -- a table of every paper (P-number, sitting/date, book id), noting any that are exact duplicates of another (same content) so they're counted once in the frequency analysis.
1. Exam structure -- time allowed, total marks, section breakdown, compulsory vs choice, as actually observed across the papers (note any changes over time).
2. Topic frequency analysis -- a table of recurring archetypes (paraphrases/near-verbatim repeats count as the same archetype) with exactly which P-numbers contain each, a frequency count, and a band (Guaranteed / High-frequency / Occasional / Rare).
3. Ranked archetypes -- the same list organised by band, as a study priority order.
4. Worked solutions -- for every recurring numeric/calculation archetype, show the actual method and arithmetic using the real numbers printed on the real papers. Show your work step by step. If a paper's printed numbers are internally inconsistent or physically/logically impossible (e.g. an impossible value for a named constant, a missing piece of data needed to solve it, a probable typo), say so explicitly, explain why, and show how to handle it for exam method-marks -- do not silently paper over a bad number, and do not silently invent a value it didn't print without flagging it as your own substitution.
5. Model theory/short-answer answers -- for recurring non-numeric questions, give model answers scaled to the mark value the paper indicates (short definition for 1-2 marks, fuller explanation with mechanism for higher marks).
6. Figure-dependent questions -- note explicitly which recurring questions depend on a diagram/table that the text extraction could not capture (call this out honestly rather than guessing at unseen figure content), so the student knows to check the original files.
7. Week-by-week study plan -- from today until finals, sequenced by dependency (foundational topics first) and weighted toward the Guaranteed/High-frequency archetypes, ending in timed past-paper practice.

Rules:
- Base every claim ONLY on the text actually provided. Do not invent marks, dates, paper counts, or numeric values that are not printed on a paper -- if you must assume a missing value to demonstrate method, say explicitly that you are assuming it.
- Verify arithmetic carefully -- re-derive each worked answer, don't just assert a result.
- If the extracted text looks garbled/incomplete for some papers (OCR/table artifacts, missing images), note it briefly rather than guessing at what was lost.
- Output must be a single, complete, well-formed markdown document. No preamble, no meta-commentary about being an AI or about your process -- just the document.

Style example (structure and rigor only -- unrelated Physics content, do not reuse):

{style_example}
"""


def call_claude(client: anthropic.Anthropic, corpus: str, system_prompt: str) -> str:
    chunks = []
    start = time.time()
    with client.messages.stream(
        model=MODEL,
        max_tokens=128000,
        system=[{"type": "text", "text": system_prompt, "cache_control": {"type": "ephemeral"}}],
        output_config={"effort": "high"},
        messages=[{"role": "user", "content": corpus}],
    ) as stream:
        for event in stream:
            if event.type == "content_block_delta":
                if event.delta.type == "text_delta":
                    chunks.append(event.delta.text)
                    if len(chunks) % 40 == 0:
                        print(".", end="", flush=True)
                elif event.delta.type == "thinking_delta":
                    if len(chunks) == 0 and int(time.time() - start) % 2 == 0:
                        print("t", end="", flush=True)
        final = stream.get_final_message()
    print(f" ({time.time() - start:.0f}s, stop={final.stop_reason})")

    if final.stop_reason == "refusal":
        raise RuntimeError(f"Claude declined this request: {final.stop_details}")

    text = "".join(chunks).strip()
    if final.stop_reason == "max_tokens":
        print("  !! TRUNCATED: hit max_tokens before finishing. Raise max_tokens or lower effort.")
        text += "\n\n> **[TRUNCATED -- ran out of max_tokens before this guide finished. Re-run to get the rest.]**"
    return text


def run_unit(client: anthropic.Anthropic, root: Path, unit_code: str, system_prompt: str):
    unit_dir = root / unit_code
    papers = load_papers(unit_dir)
    if not papers:
        print(f"  {unit_code}: no extracted papers found, skipping")
        return

    corpus = build_corpus(papers)
    print(f"  {unit_code}: {len(papers)} papers, ~{len(corpus) // 4} input tokens")
    guide_md = call_claude(client, corpus, system_prompt)

    guides_dir = root / "revision_guides"
    guides_dir.mkdir(exist_ok=True)
    backup_old_guide(guides_dir, unit_code)
    out_path = guides_dir / f"{unit_code}_Revision_Guide.md"
    out_path.write_text(guide_md, encoding="utf-8")
    print(f"    -> wrote {out_path} ({len(guide_md)} chars)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--unit", action="append", choices=UNITS)
    args = parser.parse_args()

    load_dotenv()
    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("Set ANTHROPIC_API_KEY in a local .env file (see .env.example).")

    style_example = STYLE_EXAMPLE_PATH.read_text(encoding="utf-8")
    system_prompt = SYSTEM_PROMPT_TEMPLATE.format(
        finals_month=FINALS_MONTH,
        today=date.today().isoformat(),
        style_example=style_example,
    )

    client = anthropic.Anthropic()
    root = Path(__file__).resolve().parent.parent
    for unit_code in args.unit or UNITS:
        print(f"Building guide for {unit_code}...")
        run_unit(client, root, unit_code, system_prompt)


if __name__ == "__main__":
    sys.exit(main())
