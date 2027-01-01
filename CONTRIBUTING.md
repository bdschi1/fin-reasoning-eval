# Contributing

```bash
git clone https://github.com/bdschi1/fin-reasoning-eval.git
cd fin-reasoning-eval
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
```

## Report a problem with a question

Open an issue with the problem id, your reading of the question and the number you get. Disagreement from practitioners is the most useful contribution.

## Add a computed problem

1. Add a function to `finreason/designs.py`. Compute the answer from the figures stated in the prompt.
2. Give three named mistakes, each with the number it produces.
3. Run `python -m finreason.build`, then `pytest -q`.
4. Solve one variant by hand before you open the pull request.
