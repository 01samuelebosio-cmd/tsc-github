# TSC GitHub: a reproducible research repository

[![CI](https://github.com/lorenzoschena/tsc-github/actions/workflows/ci.yml/badge.svg)](https://github.com/lorenzoschena/tsc-github/actions/workflows/ci.yml)
[![Docs](https://github.com/lorenzoschena/tsc-github/actions/workflows/docs.yml/badge.svg)](https://lorenzoschena.github.io/tsc-github/)

Course repository of the GitHub lecture of *Tools for Scientific Computing* (TSC 7–8),
von Karman Institute for Fluid Dynamics, 2026–27.

It is a **template**: click *Use this template* to get your own copy with everything below already set up.
The code inside is a small Monte Carlo integrator. It is the test bench, not the point.
The point is the workflow around it, which you can copy into your own research code.

| What | Where | What it shows |
|---|---|---|
| Locked environment | `pyproject.toml`, `uv.lock` | anyone can rebuild your exact environment with `uv sync` |
| Tests | `tests/` | known answers that must keep holding |
| Continuous integration | `.github/workflows/ci.yml` | tests run on Linux and Windows for every pull request |
| Documentation website | `docs/`, `.github/workflows/docs.yml` | Sphinx docs built from docstrings, published on GitHub Pages |
| Paper | `paper/`, `.github/workflows/paper.yml` | a JOSS-style paper compiled to PDF on every change |
| Release | `.github/workflows/release.yml` | a git tag becomes a package on TestPyPI, with no stored passwords |
| Issue and PR templates | `.github/ISSUE_TEMPLATE/`, `.github/pull_request_template.md` | issues written as specifications, PRs with a checklist |
| Agent instructions | `AGENTS.md` | how AI coding agents (and humans) should work in this repository |
| Citation | `CITATION.cff` | GitHub's *Cite this repository* button |

## Quick start

```bash
git clone https://github.com/lorenzoschena/tsc-github.git
cd tsc-github
uv sync --locked   # locked versions for your platform and Python
uv run pytest      # run the tests
```

Without uv: `python -m venv .venv && source .venv/bin/activate && pip install -e . pytest`.

## The lecture exercises

They are on the documentation website: **[Tutorial](https://lorenzoschena.github.io/tsc-github/tutorial.html)**.

## Contributors

Lorenzo Schena, Francisco Torres Herrador, Miguel A. Mendez, and the RM students in the
[Hall of Fame](https://lorenzoschena.github.io/tsc-github/hall_of_fame.html).
