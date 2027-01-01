import json
import math
from collections import Counter, defaultdict

import pytest

from finreason import build as B
from finreason import score as S
from finreason.__main__ import baselines

ALL = S.load("dev") + S.load("test")


def test_files_match_a_fresh_build():
    for split in ("dev", "test"):
        rows = [r for r in B.build() if r["split"] == split]
        assert (B.DATA / f"computed_{split}.jsonl").read_text(encoding="utf-8") == B.dump(rows)


def test_no_design_or_question_is_shared_between_splits():
    where = defaultdict(set)
    for p in ALL:
        where[p["design"]].add(p["split"])
    assert all(len(v) == 1 for v in where.values())
    assert len({p["question"] for p in ALL}) == len(ALL)
    assert len({p["id"] for p in ALL}) == len(ALL)


@pytest.mark.parametrize("p", ALL, ids=lambda p: p["id"])
def test_problem_is_well_formed(p):
    assert math.isfinite(p["answer"]) and p["tolerance"] > 0
    assert len(set(p["options"].values())) == 4
    assert p["options"][p["correct_option"]] == p["answer_text"]
    assert set(p["option_mistakes"]) == set("ABCD") - {p["correct_option"]}
    for t in p["traps"]:
        assert abs(t["value"] - p["answer"]) > 2 * p["tolerance"]


@pytest.mark.parametrize("p", ALL, ids=lambda p: p["id"])
def test_scorer_accepts_the_key_and_names_each_mistake(p):
    assert S.grade(p, f"Working.\nANSWER: {p['answer_text']}", "open")["correct"]
    assert S.grade(p, f"ANSWER: {p['answer']:.{p['decimals']}f}", "open")["correct"]
    assert S.grade(p, f"ANSWER: {p['correct_option']}", "choice")["correct"]
    for t in p["traps"]:
        got = S.grade(p, f"ANSWER: {B.show(t['value'], p['unit'], p['decimals'])}", "open")
        assert not got["correct"] and got["mistake"] in {x["mistake"] for x in p["traps"]}
    for letter in p["option_mistakes"]:
        assert not S.grade(p, f"ANSWER: {letter}", "choice")["correct"]


def test_guessing_does_not_pay():
    assert max(baselines("test").values()) <= 0.40
    assert set(Counter(p["correct_option"] for p in ALL).values()) == {len(ALL) // 4}


@pytest.mark.parametrize("text,unit,want", [
    ("ANSWER: 12.3%", "%", 12.3),
    ("**ANSWER:** \u22121.4%", "%", -1.4),
    ("Answer: -$0.02", "$ per share", -0.02),
    ("ANSWER: $-0.02", "$ per share", -0.02),
    ("ANSWER: ($0.02)", "$ per share", -0.02),
    ("ANSWER: (-$0.02)", "$ per share", -0.02),
    ("ANSWER: $1.3 billion", "$M", 1300),
    ("ANSWER: $2,289M", "$M", 2289),
    ("ANSWER: -0.46%", "bps", -46),
    ("ANSWER: 150 bps", "%", 1.5),
    ("ANSWER: 250,000 shares", "million shares", 0.25),
    ("ANSWER: 0.250 million shares", "million shares", 0.25),
    ("ANSWER: 5\nOn reflection.\nANSWER: 7", "days", 7),
    ("The answer is roughly seven", "days", None),
    ("", "days", None),
])
def test_number_parsing(text, unit, want):
    got = S.parse_number(text, unit)
    assert got is None if want is None else got == pytest.approx(want)


@pytest.mark.parametrize("text,want", [
    ("ANSWER: B", "B"), ("**ANSWER: c.**", "C"), ("ANSWER: (D) $4M", "D"), ("ANSWER: option A", "A"),
    ("ANSWER: Because", None), ("B", None),
])
def test_letter_parsing(text, want):
    assert S.parse_letter(text) == want


def test_summary_refuses_gaps_and_duplicates():
    ps = S.load("dev")
    rs = [S.grade(p, f"ANSWER: {p['answer_text']}", "open") for p in ps]
    assert S.summarize(ps, rs)["accuracy"] == 1
    with pytest.raises(ValueError):
        S.summarize(ps, rs[:-1])
    with pytest.raises(ValueError):
        S.summarize(ps, rs + rs[:1])


def test_command_line_scores_a_file(tmp_path, capsys):
    from finreason.__main__ import main
    f = tmp_path / "a.jsonl"
    f.write_text("".join(json.dumps({"id": p["id"], "response": f"ANSWER: {p['answer_text']}"}) + "\n" for p in S.load("dev")))
    main(["score", str(f), "--split", "dev"])
    assert "100.0% of 40" in capsys.readouterr().out
