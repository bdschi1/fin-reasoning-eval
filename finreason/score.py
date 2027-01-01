"""Score answers to the computed track."""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from random import Random

DATA = Path(__file__).resolve().parent.parent / "data" / "v2"
UNIT_WORDS = {
    "%": "a percentage", "$M": "millions of dollars", "$": "dollars", "$ per share": "dollars per share",
    "bps": "basis points", "days": "days", "years": "years", "million shares": "millions of shares",
}
_ANSWER = re.compile(r"answer\W{0,6}[:=]\W{0,4}?(.+)", re.I)
_NUMBER = re.compile(r"(\()?\s*([-+\u2212\u2013]?)\s*\$?\s*([-\u2212]?)\s*(\d[\d,]*\.?\d*|\.\d+)")


def load(split: str) -> list[dict]:
    with open(DATA / f"computed_{split}.jsonl", encoding="utf-8") as f:
        return [json.loads(line) for line in f]


def prompt_for(p: dict, mode: str) -> str:
    """mode is 'open' (give a number) or 'choice' (pick a letter)."""
    if mode == "choice":
        opts = "\n".join(f"{k}. {v}" for k, v in p["options"].items())
        return f"{p['question']}\n\n{opts}\n\nWork it through, then finish with one line: ANSWER: <letter>"
    n = p["decimals"]
    places = "a whole number" if n == 0 else f"{n} decimal place{'s' if n > 1 else ''}"
    return (f"{p['question']}\n\nWork it through, then finish with one line: ANSWER: <number>. "
            f"Give it in {UNIT_WORDS[p['unit']]}, to {places}. Use a minus sign for any decline, miss or loss.")


def answer_line(text: str) -> str | None:
    hits = _ANSWER.findall(text or "")
    return hits[-1].strip() if hits else None


def parse_number(text: str, unit: str) -> float | None:
    """Read the number on the final answer line, in the problem's unit."""
    line = answer_line(text)
    if line is None:
        return None
    m = _NUMBER.search(line)
    if not m:
        return None
    value = float(m.group(4).replace(",", ""))
    if m.group(2) in ("-", "\u2212", "\u2013") or m.group(3) or (m.group(1) and re.match(r"\s*%?\s*[MB]?\s*\)", line[m.end():])):
        value = -value
    tail = line[m.end():].strip().lower()
    if unit == "$M" and re.match(r"(b\b|bn|billion)", tail):
        value *= 1000
    elif unit == "bps" and tail.startswith("%"):
        value *= 100
    elif unit == "%" and re.match(r"(bps|bp\b|basis)", tail):
        value /= 100
    elif unit == "million shares" and not re.match(r"(m\b|mm|million)", tail) and abs(value) >= 1000:
        value /= 1e6
    return value


def parse_letter(text: str) -> str | None:
    line = answer_line(text)
    m = re.match(r"\W*(?:option\s+)?([A-D])\b", line, re.I) if line else None
    return m.group(1).upper() if m else None


def grade(p: dict, text: str, mode: str) -> dict:
    """Return correct, the parsed answer, and the named mistake if it matches one."""
    if mode == "choice":
        got = parse_letter(text)
        return {"id": p["id"], "parsed": got, "correct": got == p["correct_option"],
                "mistake": p["option_mistakes"].get(got) if got else "no answer line"}
    got = parse_number(text, p["unit"])
    if got is None:
        return {"id": p["id"], "parsed": None, "correct": False, "mistake": "no answer line"}
    tol = p["tolerance"] + 1e-9
    if abs(got - p["answer"]) <= tol:
        return {"id": p["id"], "parsed": got, "correct": True, "mistake": None}
    for t in p["traps"]:
        if abs(got - t["value"]) <= tol:
            return {"id": p["id"], "parsed": got, "correct": False, "mistake": t["mistake"]}
    return {"id": p["id"], "parsed": got, "correct": False, "mistake": "other"}


def interval(groups: list[list[bool]], draws: int = 2000) -> tuple[float, float]:
    """95% bootstrap interval that resamples designs, since variants of one design are alike."""
    rng = Random(7)
    means = []
    for _ in range(draws):
        pick = [groups[rng.randrange(len(groups))] for _ in groups]
        flat = [x for g in pick for x in g]
        means.append(sum(flat) / len(flat))
    means.sort()
    return means[int(0.025 * draws)], means[int(0.975 * draws) - 1]


def summarize(problems: list[dict], results: list[dict]) -> dict:
    by_id = {r["id"]: r for r in results}
    if len(by_id) != len(results):
        raise ValueError("the same problem id appears twice in the results")
    missing = [p["id"] for p in problems if p["id"] not in by_id]
    if missing:
        raise ValueError(f"{len(missing)} problems have no result, first: {missing[0]}")
    groups, topic, level, mistakes = defaultdict(list), defaultdict(list), defaultdict(list), Counter()
    for p in problems:
        r = by_id[p["id"]]
        groups[p["design"]].append(r["correct"])
        topic[p["topic"]].append(r["correct"])
        level[p["difficulty"]].append(r["correct"])
        if not r["correct"]:
            mistakes[(p["design"], r["mistake"])] += 1
    flat = [x for g in groups.values() for x in g]
    lo, hi = interval(list(groups.values()))

    def rate(d):
        return {k: {"right": sum(v), "of": len(v)} for k, v in sorted(d.items())}
    return {
        "problems": len(flat), "accuracy": sum(flat) / len(flat), "interval_95": [lo, hi],
        "designs_right_on_every_variant": sum(all(g) for g in groups.values()), "designs": len(groups),
        "by_topic": rate(topic), "by_difficulty": rate(level),
        "mistakes": [{"design": d, "mistake": m, "count": n} for (d, m), n in mistakes.most_common()],
    }


def report(s: dict) -> str:
    out = [f"Right: {s['accuracy']:.1%} of {s['problems']} (95% interval {s['interval_95'][0]:.1%} to {s['interval_95'][1]:.1%})",
           f"Designs right on every variant: {s['designs_right_on_every_variant']} of {s['designs']}"]
    for title, key in (("Topic", "by_topic"), ("Difficulty", "by_difficulty")):
        out.append(f"\n{title}")
        out += [f"  {k:<14}{v['right']:>4} of {v['of']}" for k, v in s[key].items()]
    if s["mistakes"]:
        out.append("\nMost common mistakes")
        out += [f"  {m['count']}x {m['design']}: {m['mistake']}" for m in s["mistakes"][:10]]
    return "\n".join(out)
