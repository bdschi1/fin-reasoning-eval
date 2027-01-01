"""Command line.

    python -m finreason prompts   --split test --mode open --out prompts.jsonl
    python -m finreason run       --provider anthropic --model MODEL --out answers.jsonl
    python -m finreason score     answers.jsonl --split test --mode open
    python -m finreason baselines
    python -m finreason sheet     answers.jsonl --out sheet.csv
    python -m finreason grade     answers.jsonl --provider openai --model MODEL --out grades.json
    python -m finreason agreement sheet.csv grades.json

An answers file has one JSON object per line: {"id": ..., "response": ...}.
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

from finreason import judgment as J
from finreason import score as S
from finreason.models import connect, with_retry

CASE_SUFFIX = "\n\nGive your decision first, then your reasoning with the arithmetic, then what would change your view. Use at most 250 words."


def read_answers(path: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for n, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if line.strip():
            row = json.loads(line)
            if row["id"] in out:
                raise SystemExit(f"{path} line {n}: {row['id']} appears twice")
            out[row["id"]] = row["response"]
    return out


def prompts(track: str, split: str, mode: str) -> list[dict]:
    if track == "judgment":
        return [{"id": c["id"], "prompt": c["prompt"] + CASE_SUFFIX} for c in J.load_cases()]
    return [{"id": p["id"], "prompt": S.prompt_for(p, mode)} for p in S.load(split)]


def baselines(split: str) -> dict[str, float]:
    """What a guesser scores on the multiple-choice form without reading the question."""
    ps = S.load(split)

    def hit(pick):
        return sum(pick(p) == p["correct_option"] for p in ps) / len(ps)

    def num(text):
        return float("".join(ch for ch in text if ch in "0123456789.-"))
    out = {f"always {x}": hit(lambda p, x=x: x) for x in "ABCD"}
    out["longest option"] = hit(lambda p: max(p["options"], key=lambda k: len(p["options"][k])))
    out["largest number"] = hit(lambda p: max(p["options"], key=lambda k: num(p["options"][k])))
    out["smallest number"] = hit(lambda p: min(p["options"], key=lambda k: num(p["options"][k])))
    out["second-largest number"] = hit(lambda p: sorted(p["options"], key=lambda k: num(p["options"][k]))[2])
    out["second-smallest number"] = hit(lambda p: sorted(p["options"], key=lambda k: num(p["options"][k]))[1])
    return out


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="finreason", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def add(name, *flags):
        p = sub.add_parser(name)
        if "answers" in flags:
            p.add_argument("answers")
        if "track" in flags:
            p.add_argument("--track", choices=["computed", "judgment"], default="computed")
        if "split" in flags:
            p.add_argument("--split", choices=["dev", "test"], default="test")
        if "mode" in flags:
            p.add_argument("--mode", choices=["open", "choice"], default="open")
        if "model" in flags:
            p.add_argument("--provider", required=True, choices=["anthropic", "openai", "huggingface", "ollama"])
            p.add_argument("--model", required=True)
            p.add_argument("--max-tokens", type=int, default=8000)
        if "out" in flags:
            p.add_argument("--out", required=True)
        return p
    add("prompts", "track", "split", "mode", "out")
    add("run", "track", "split", "mode", "model", "out")
    add("score", "answers", "split", "mode").add_argument("--json", help="also save the summary here")
    add("baselines", "split")
    add("sheet", "answers", "out")
    add("grade", "answers", "model", "out")
    p = add("agreement")
    p.add_argument("sheet")
    p.add_argument("grades")
    a = ap.parse_args(argv)

    if a.cmd == "prompts":
        rows = prompts(a.track, a.split, a.mode)
        Path(a.out).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
        print(f"{len(rows)} prompts written to {a.out}")
    elif a.cmd == "run":
        ask, out = connect(a.provider, a.model, a.max_tokens), Path(a.out)
        done = read_answers(a.out) if out.exists() else {}
        rows = prompts(a.track, a.split, a.mode)
        with open(out, "a", encoding="utf-8") as f:
            for i, r in enumerate(rows, 1):
                if r["id"] in done:
                    continue
                reply = with_retry(ask, r["prompt"])
                f.write(json.dumps({"id": r["id"], "response": reply, "model": a.model, "mode": a.mode,
                                    "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}, ensure_ascii=False) + "\n")
                f.flush()
                print(f"{i}/{len(rows)} {r['id']}")
    elif a.cmd == "score":
        ps, ans = S.load(a.split), read_answers(a.answers)
        absent = [p["id"] for p in ps if p["id"] not in ans]
        if absent:
            raise SystemExit(f"{len(absent)} problems have no answer, first: {absent[0]}")
        summary = S.summarize(ps, [S.grade(p, ans[p["id"]], a.mode) for p in ps])
        print(S.report(summary))
        if a.json:
            Path(a.json).write_text(json.dumps(summary, indent=2), encoding="utf-8")
    elif a.cmd == "baselines":
        for k, v in baselines(a.split).items():
            print(f"{k:<24}{v:.1%}")
    elif a.cmd == "sheet":
        cases = [c for c in J.load_cases()]
        print(f"{J.write_sheet(cases, read_answers(a.answers), Path(a.out))} rows written to {a.out}")
    elif a.cmd == "grade":
        ask, ans = connect(a.provider, a.model, a.max_tokens), read_answers(a.answers)
        cases = [c for c in J.load_cases() if c["id"] in ans]
        grades = {c["id"]: J.parse_grade(c, with_retry(ask, J.grader_prompt(c, ans[c["id"]]))) for c in cases}
        for c in cases:
            grades[c["id"]]["score"] = J.score_case(c, grades[c["id"]])
        Path(a.out).write_text(json.dumps({"grader": a.model, "grades": grades}, indent=2), encoding="utf-8")
        print(f"Mean score {sum(g['score'] for g in grades.values()) / len(grades):.1f} of 10 on {len(grades)} cases")
    elif a.cmd == "agreement":
        cases = J.load_cases()
        print(json.dumps(J.agreement(cases, J.read_sheet(cases, Path(a.sheet)),
                                     json.loads(Path(a.grades).read_text(encoding="utf-8"))["grades"]), indent=2))


if __name__ == "__main__":
    main()
