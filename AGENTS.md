# Instructions for coding agents

This file is read by AI coding agents (Claude Code, Codex, Copilot...) before they work on
this repository. Humans can read it too: it is the shortest description of how we work here.

## What this repository is
A small Monte Carlo integrator (`montecarlo/`) used to teach reproducible research software.
Keep the code simple and readable for students; prefer clarity over cleverness.

## Environment and commands
- Set up: `uv sync --locked` (uses the locked versions in `uv.lock`; do not edit the lock file by hand).
- Tests: `uv run pytest`. They must pass before you open a pull request.
- Lint: `uv run ruff check .`
- Docs: `uv run sphinx-build -W -b html docs/source docs/_build/html`

## How to contribute
- Work on a branch and open a pull request. Add `Closes #<issue>` when the change fixes that issue.
- Do one thing per pull request. Keep the diff small.
- Every bug fix comes with a test that fails before the fix.
- Do not change numerical results (e.g. the default seed, the estimator) unless the issue asks for it, and say so in the PR.
- Write NumPy-style docstrings: they become the website's API reference.
- Never commit secrets, data files, or anything in `.venv/` or `docs/_build/`.
