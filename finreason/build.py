"""Build the computed track from designs.py. Same seed, same file, every time.

    python -m finreason.build            # write data/v2/computed_{dev,test}.jsonl
    python -m finreason.build --check    # fail if the files on disk differ
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
import zlib
from pathlib import Path
from random import Random

from finreason.designs import DESIGNS, Design, Draft
from finreason.judgment import load_cases

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "v2"
SEED = 20270101
VARIANTS = 4
LETTERS = "ABCD"

# Whole designs go to one split, so a test problem is never a reworded dev problem.
DEV_DESIGNS = {
    "organic_growth", "billings_growth", "wacc_market_weights", "expected_return_position",
    "beta_adjusted_net", "drawdown_recovery", "alpha_after_beta", "implied_growth",
    "min_var_hedge", "capitalized_software",
}


def show(value: float, unit: str, decimals: int) -> str:
    value = round(value, decimals)
    if value == 0:
        value = 0.0
    sign, size = ("-" if value < 0 else ""), f"{abs(value):,.{decimals}f}"
    if unit == "$M":
        return f"{sign}${size}M"
    if unit in ("$", "$ per share"):
        return f"{sign}${size}"
    if unit == "%":
        return f"{sign}{size}%"
    return f"{sign}{size} {unit}"


def tolerance(d: Draft) -> float:
    """One unit in the last requested place, unless the design sets its own."""
    return d.tolerance or 10 ** -d.decimals


def tidy(text: str) -> str:
    """Fix grammar that depends on the values drawn."""
    text = re.sub(r"s's\b", "s'", text)
    text = re.sub(r"\b([Aa]) (?=(?:8|11|18)%)", r"\1n ", text)
    return re.sub(r"\$(\d{4,})(?=M)", lambda m: f"${int(m.group(1)):,}", text)


def problems_with(d: Draft) -> str | None:
    """Return why a draft is unusable, or None."""
    values = [d.answer] + [v for _, v in d.traps]
    if not all(math.isfinite(v) for v in values):
        return "not finite"
    if len({show(v, d.unit, d.decimals) for v in values}) != len(values):
        return "two options look the same"
    scaled = abs(d.answer) * 10 ** d.decimals
    if abs(scaled - math.floor(scaled) - 0.5) < 1e-6:
        return "answer sits on a rounding tie"
    tol = tolerance(d)
    gap = max(3 * tol, 0.02 * abs(d.answer))
    for label, v in d.traps:
        if abs(v - d.answer) <= gap:
            return f"trap too close: {label}"
    return None


def draw(design: Design, n: int) -> list[Draft]:
    """Draw n usable variants with different answers."""
    rng = Random(SEED + zlib.crc32(design.key.encode()))
    kept: list[Draft] = []
    for _ in range(2000):
        d = design.fn(rng)
        if problems_with(d):
            continue
        if any(k.prompt == d.prompt or show(k.answer, k.unit, k.decimals) == show(d.answer, d.unit, d.decimals) for k in kept):
            continue
        kept.append(d)
        if len(kept) == n:
            return kept
    raise RuntimeError(f"{design.key}: only {len(kept)} usable variants")


def build() -> list[dict]:
    rows = []
    for i, design in enumerate(DESIGNS):
        for v, d in enumerate(draw(design, VARIANTS)):
            rng = Random(SEED * 31 + i * 101 + v)
            slot = (i + v) % 4                       # each letter is right equally often
            traps = list(d.traps)
            rng.shuffle(traps)
            options, notes = {}, {}
            rest = iter(traps)
            for j, letter in enumerate(LETTERS):
                if j == slot:
                    options[letter] = show(d.answer, d.unit, d.decimals)
                else:
                    label, value = next(rest)
                    options[letter] = show(value, d.unit, d.decimals)
                    notes[letter] = label
            rows.append({
                "id": f"{design.key}-{v + 1}",
                "design": design.key,
                "topic": design.topic,
                "difficulty": design.difficulty,
                "skill": design.skill,
                "split": "dev" if design.key in DEV_DESIGNS else "test",
                "question": tidy(d.prompt),
                "unit": d.unit,
                "decimals": d.decimals,
                "answer": round(d.answer, 6),
                "answer_text": show(d.answer, d.unit, d.decimals),
                "tolerance": round(tolerance(d), 6),
                "solution": [tidy(x) for x in d.steps],
                "traps": [{"mistake": label, "value": round(value, 6)} for label, value in d.traps],
                "options": options,
                "correct_option": LETTERS[slot],
                "option_mistakes": notes,
            })
    return rows


def dump(rows: list[dict]) -> str:
    return "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)


def cases_page(cases: list[dict]) -> str:
    """Readable copy of the judgment cases."""
    out = ["# Judgment cases", "", f"{len(cases)} cases, each worth 10 points. A critical error caps the score at 3.",
           "", "This page is built from `data/v2/judgment.jsonl` by `python -m finreason.build`. Edit that file, not this one.", ""]
    for c in cases:
        out += [f"## {c['id']}. {c['topic'].capitalize()}, {c['difficulty']}", "", tidy_md(c["prompt"]), "",
                "<details><summary>Reference answer and rubric</summary>", "", tidy_md(c["reference_answer"]), "",
                "| Points | Criterion |", "|---|---|"]
        out += [f"| {r['points']} | {tidy_md(r['criterion'])} |" for r in c["rubric"]]
        out += ["", "Critical errors:", ""] + [f"- {tidy_md(e)}" for e in c["critical_errors"]] + ["", "</details>", ""]
    return "\n".join(out)


def tidy_md(text: str) -> str:
    """Keep GitHub from reading dollar signs as math and bare symbols as markup."""
    return text.replace("|", "\\|").replace("*", "\\*").replace("$", "&#36;").replace("^", "&#94;").replace("<", "&lt;")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    rows = build()
    DATA.mkdir(parents=True, exist_ok=True)
    stale = False
    page, text = ROOT / "docs" / "judgment-cases.md", cases_page(load_cases())
    if args.check:
        if not page.exists() or page.read_text(encoding="utf-8") != text:
            print(f"out of date: {page.name}")
            stale = True
    else:
        page.parent.mkdir(exist_ok=True)
        page.write_text(text, encoding="utf-8")
    for split in ("dev", "test"):
        part = [r for r in rows if r["split"] == split]
        path, text = DATA / f"computed_{split}.jsonl", dump(part)
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                print(f"out of date: {path.name}")
                stale = True
        else:
            path.write_text(text, encoding="utf-8")
            print(f"{path.name}: {len(part)} problems, {len({r['design'] for r in part})} designs")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
