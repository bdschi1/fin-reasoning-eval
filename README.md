# fin-reasoning-eval

A test of how well AI models reason about investments. It has two parts:

- **168 computed problems** on earnings, accounting, valuation, catalysts, portfolio construction, risk and performance attribution. Code computes every answer from the figures in the question.
- **24 judgment cases** that ask for a decision and the reasoning behind it. A 10-point rubric grades each one.

Most settings are healthcare and biotech long/short equity.

## What a wrong answer tells you

Each computed problem lists three named mistakes and the number each one produces. When a model gives that number, the score report names the mistake.

> Holloway Devices is about to start a Phase 3 trial that costs $60M, paid today. Results come in 3 years. With a 45% chance of success, the drug would then be worth $1,300M at that date. Otherwise it is worth nothing. At a 10% discount rate, what is the program worth today?

| Answer | What happened |
|---|---|
| **$380M** | Correct |
| $413M | Applied the success odds to the trial cost too |
| $917M | Did not apply the success odds |
| $525M | Did not discount |

The judgment cases are in [docs/judgment-cases.md](docs/judgment-cases.md), with reference answers and rubrics.

## Use it

```bash
git clone https://github.com/bdschi1/fin-reasoning-eval.git
cd fin-reasoning-eval
pip install -e ".[anthropic]"        # or ".[openai]", which also covers Ollama and Hugging Face

python -m finreason run --provider anthropic --model MODEL --out answers.jsonl
python -m finreason score answers.jsonl
```

Any other system works too. Export the prompts, collect replies as `{"id": ..., "response": ...}` lines, then score the file:

```bash
python -m finreason prompts --out prompts.jsonl
python -m finreason score answers.jsonl
```

`--mode open` asks for a number and is the default. `--mode choice` uses the same problems with four options.

For the judgment cases, grade with a model, by hand, or both, and measure how far the two agree:

```bash
python -m finreason run --track judgment --provider anthropic --model MODEL --out cases.jsonl
python -m finreason grade cases.jsonl --provider openai --model GRADER --out grades.json
python -m finreason sheet cases.jsonl --out sheet.csv      # fill in the y/n column
python -m finreason agreement sheet.csv grades.json
```

## How it was built

| Question | Answer |
|---|---|
| Where do the answers come from? | Code computes them from the stated figures. The automated tests rebuild every file and fail if one differs. |
| Can a model score by guessing? | Barely. On the multiple-choice test form, always picking the longest option scores 24%, and the best simple rule scores 35%. Chance is 25%. |
| Are test problems reworded practice problems? | No. Each of the 42 designs sits wholly in `dev` (10) or `test` (32). Each has four versions with different figures. |
| How is uncertainty reported? | The 95% interval resamples designs, because four versions of one design are not independent. |
| What happens when a call fails? | The run stops. A failed call is never scored as a wrong answer. |
| Who adds up rubric points? | Code does. The grader only marks each criterion met or not met. A critical error caps the score at 3. |
| Was the key checked? | By AI, so far. Three separate Claude sessions each solved one version of all 42 designs without the key, and all 126 answers matched. Reviewers' comments led to changes after the first two runs. The third used the released version. No outside person has reviewed it yet. |
| Do the rubrics tell good from weak? | In one trial, 24 careful answers averaged 9.8 of 10 and 24 plausible but flawed answers averaged 2.1. The grader was not told which was which. Claude wrote and graded both sets, so read this as a sanity check. Seven rubrics were adjusted afterward. |
| Was AI used? | Yes. Claude drafted the problems, cases and code under the maintainer's direction. |

## Limits

- No model results are published here yet.
- The model grader has not been compared with a human grader. Use `agreement` before you rely on it.
- Companies and figures are invented and simplified. A high score does not show that a model can run a portfolio.
- The keys are public, so a model trained after release may have seen them. Change `SEED` in `finreason/build.py` to draw new figures.
- Computed problems test method and arithmetic. The judgment cases are fewer and depend more on the grader.

## Version 1

Version 2 replaces the first 360 problems. An audit found 20 wrong keys, 16 questions that could not be answered from what was given, and 46 duplicates. The scorer also marked most bare-letter answers wrong. **Do not use version 1 results.** [CHANGES.md](CHANGES.md) has the details.

## Files

```
finreason/designs.py     the 42 problem designs
finreason/build.py       builds the computed problems
finreason/score.py       reads answers and scores them
finreason/judgment.py    rubric grading and grader agreement
finreason/models.py      connects to model providers
data/v2/                 the problems and cases
tests/                   automated checks
```

If you think a key or a rubric is wrong, please open an issue with the problem id and your number.

MIT License.
