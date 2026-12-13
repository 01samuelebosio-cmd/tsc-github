GitHub lecture cheat sheet
==========================

The course repository is `lorenzoschena/tsc-github <https://github.com/lorenzoschena/tsc-github>`_.
Bring a GitHub account, Git, and `uv <https://docs.astral.sh/uv/getting-started/installation/>`_.
Set your Git author name and email and authenticate with GitHub before pushing.

Environment
-----------

- ``pyproject.toml`` lists direct dependencies and allowed versions.
- ``uv.lock`` records resolved versions for supported Python versions and platforms.
- ``uv sync --locked`` sets up the project's ``.venv``. ``uv run`` runs commands in it.
  With ``venv`` and ``pip install -e .``, pip resolves dependency versions from the ranges.

Documentation
-------------

Read the docstring for ``generate_points`` in ``montecarlo/montecarlo.py``.
The NumPy-style ``Parameters`` section explains ``n``. Sphinx extracts it into
the :doc:`class_reference`. Guides and examples are written in ``docs/source/*.rst``.

Run the Sphinx build from the cloned repository to preview the site locally.

.. code-block:: bash

   uv run --locked sphinx-build -W -b html docs/source docs/_build/html

Open ``docs/_build/html/index.html``. The ``-W`` flag treats warnings as errors.
On GitHub, ``docs.yml`` checks the HTML build on pull requests and publishes it
to GitHub Pages after a push to ``main``. The course repository uses
**Settings → Pages → GitHub Actions** as its publishing source.

Clone and open an issue
-----------------------

.. code-block:: bash

   git clone https://github.com/lorenzoschena/tsc-github.git
   cd tsc-github
   uv sync --locked
   git status

Open ``montecarlo/montecarlo.py`` and try the documentation preview.
Check the `course issues <https://github.com/lorenzoschena/tsc-github/issues>`_
before reporting a small problem. Name the method, describe what you observed,
and say what you expected and how someone could verify it.

For example, the constructor checks ``if seed:``, so it skips ``seed=0``.
Two fresh runs with the same seed, including zero, should draw the same points.

.. _hall-of-fame-pr:

Pull request for the Hall of Fame
---------------------------------

Once we've looked at the issues, use the same local clone for a small docs change.

1. Click **Fork** on the course repository. Add your fork as a second remote and
   create a branch. Replace ``<you>`` with your GitHub username. Use the actual
   URL if your fork has a different name.

   .. code-block:: bash

      git remote add fork https://github.com/<you>/tsc-github.git
      git switch -c hall-of-fame/<you>

2. Add your name under TSC 2026/2027 in ``docs/source/hall_of_fame.rst``.
   Preview it locally, check the diff, and push your branch to the fork.

   .. code-block:: bash

      git diff
      git add docs/source/hall_of_fame.rst
      git commit -m "Add my name to the Hall of Fame"
      git push -u fork hall-of-fame/<you>

3. On GitHub, open a pull request. Select your fork and branch as the source
   and ``lorenzoschena/tsc-github:main`` as the base. Use **compare across forks**
   if GitHub does not offer the branch automatically. Leave the Monte Carlo issue
   open for a future fix.
4. Check **Files changed** and **Checks**. After review, merge, and deployment,
   your name appears in the :doc:`hall_of_fame`.

Automation
----------

- **Paper.** A push to ``main`` runs ``paper.yml``. It compiles
  ``paper/paper.tex`` with its BibTeX references and uploads the PDF. In
  **Actions → Paper draft**, open a successful run and download **paper**
  from the artifacts. To build it locally with LaTeX installed, run
  ``latexmk -pdf -cd -outdir=build paper/paper.tex``.
- **Tests.** Run ``uv run --locked pytest`` locally. The rectangle test
  checks that the estimated area is within 0.2 of 2. ``ci.yml`` runs tests
  on Linux and Windows on pull requests and pushes to ``main``.

AI collaboration
----------------

Give the agent a clear issue and a way to verify its work. ``AGENTS.md``
records the project's commands and conventions. Review the diff and the
numerical assumptions yourself before merging.
