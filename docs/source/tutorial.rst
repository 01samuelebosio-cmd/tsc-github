Tutorial: a reproducible research repository
============================================

These are the hands-on exercises of the TSC lecture on GitHub. They all use this
repository as a test bench: the Monte Carlo integrator is small on purpose, so we can
focus on the *workflow* around the code.

In class you will set up a repository with a locked environment, tests that run on
every pull request, and a documentation website. Exercises 6 and 7 take you through
a paper draft and a release to TestPyPI after class.
You will practise **issue → branch → pull request → checks → review → merge**.
Keep that loop in mind: in the next lecture, the author of the pull request will be an AI agent.

Before the lecture
------------------

- A GitHub account, and `git <https://git-scm.com>`_ installed (``git --version``).
- `uv <https://docs.astral.sh/uv/getting-started/installation/>`_ installed (``uv --version``).
  We used it in TSC 5–6 already.
- Tell git who you are, once per computer:

  .. code-block:: bash

      git config --global user.name  "Your Name"
      git config --global user.email "you@example.com"

- Log in so that ``git push`` works: either install the `GitHub CLI <https://cli.github.com>`_
  and run ``gh auth login``, or set up an SSH key.

Exercise 1 — Your own copy (10 min)
-----------------------------------

1. On the course repository page, click **Use this template → Create a new repository**.
   Make it public and call it ``tsc-github``. (A template gives you a fresh copy with all the workflows,
   but without the history. A *fork*, which we use in exercise 8, stays linked to the original.)
2. Clone it and build the environment:

   .. code-block:: bash

       git clone https://github.com/<you>/tsc-github.git
       cd tsc-github
       uv sync --locked
       uv run pytest

3. In **Settings → Pages**, set *Source* to **GitHub Actions**.
4. In **Actions → Docs**, select **Run workflow** on ``main``.
   Once the run succeeds, open ``https://<you>.github.io/tsc-github/``.

You have a repository, a tested local environment and a website.

Exercise 2 — Make it reproducible (15 min)
------------------------------------------

1. Open ``pyproject.toml`` and ``uv.lock``. What is the difference between them?
2. Create a branch and add a dependency:

   .. code-block:: bash

       git switch -c add-scipy
       uv add scipy
       git diff --stat          # both pyproject.toml and uv.lock changed

3. Write ``examples/reproduce.py``. With a fixed seed, it should compute the area of the
   unit circle with 10 000 points and print it. Run it twice with ``uv run python examples/reproduce.py``.
   Do you get the same number both times? What about without the seed?
4. Commit ``pyproject.toml``, ``uv.lock`` and the script together, with a message that says *why*:

   .. code-block:: bash

       git add pyproject.toml uv.lock examples/reproduce.py
       git commit -m "Add reproducible circle-area example (seed 8)"


Exercise 3 — Your first pull request (15 min)
---------------------------------------------

1. Push the branch: ``git push -u origin add-scipy``.
2. On GitHub, open a **pull request** into ``main``. Fill in the template.
3. Watch the checks. *CI* runs the tests on Linux and Windows, and *Docs* builds the website.
4. Look at the **Files changed** tab. This is the diff a reviewer reads.
5. Merge it. Back on your machine:

   .. code-block:: bash

       git switch main
       git pull

6. Ask your neighbour to clone your repository, run ``uv sync --locked``, and
   run ``uv run python examples/reproduce.py``. Use the same Python version and
   compare the numbers.

Exercise 4 — Issues as specifications, reviews as quality control (25 min, in pairs)
------------------------------------------------------------------------------------

The integrator has some known problems. Pick one:

a. ``compute_integral`` evaluates every sample point **twice** (and creates two process pools).
b. ``seed=0`` is silently ignored, because of ``if seed:``.
c. ``_get_nproc`` is not implemented, and the pool always uses 8 processes.
d. The process pool is never closed.

1. Add your partner as a collaborator (**Settings → Collaborators**).
2. **Partner A** opens an issue on **B**'s repository using the *Task* template.
   The goal, the acceptance criteria and how to verify must be precise enough that
   B can do the work *without asking a single question*.
3. **B** creates a branch, fixes the problem, adds a test, and opens a pull request whose
   description says ``Closes #<issue number>``.
4. **A** reviews it in **Files changed**. Leave at least one inline comment and one
   *suggested change* (the ± button). Then choose *Request changes* or *Approve*.
5. B addresses the review, and A approves and merges. The issue closes automatically.
6. Swap roles.

Discuss together: was the issue clear enough? What did the reviewer actually check?

Exercise 5 — Protect ``main`` (10 min)
--------------------------------------

1. **Settings → Rules → Rulesets → New branch ruleset**. Target the default branch,
   set enforcement to **Active**, leave the bypass list empty, and enable:

   - *Require a pull request before merging*, with 1 required approval
   - *Require status checks to pass*, adding the *CI* test jobs
   - *Block force pushes*

2. Update your local ``main`` and branch from it. Break a test on purpose (for example,
   change the expected area to 3) and commit. Run ``git push origin HEAD:main``.
   The ruleset should reject the push.
3. Push the branch normally and open a pull request. Check that the failing test blocks
   the merge, then close the pull request.

From now on, nothing reaches ``main`` unless the tests pass and a person approved it.

Exercise 6 — Write the paper on a branch (take-home, 10 min)
------------------------------------------------------------

1. Update ``main``, then run ``git switch -c paper``. Edit ``paper/paper.md``: add yourself as an author and
   write one sentence in the *Statement of need*. Add a reference to ``paper/paper.bib`` and cite it.
2. Push the branch and open a **draft** pull request.
3. When the *Paper draft* workflow finishes, download the PDF from the run's **Artifacts**.

Your co-authors can now review the text line by line, exactly like code.
This is how papers are submitted to the `Journal of Open Source Software <https://joss.theoj.org>`_.

Exercise 7 — Release to TestPyPI (take-home, 15 min)
----------------------------------------------------

1. Package names are global, so in ``pyproject.toml`` rename the project to
   ``tsc-montecarlo-<your-github-user>``. Use that name in the ``version(...)`` call in
   ``montecarlo/__init__.py``, then run ``uv lock`` to update ``uv.lock``.
   Commit all three files and merge them through a pull request.
2. On `test.pypi.org <https://test.pypi.org>`_: **Account settings → Publishing → Add a pending publisher**.
   Use your GitHub user and repository, workflow ``release.yml``, environment ``testpypi``.
3. Tag and push. The version number is read from the tag:

   .. code-block:: bash

       git switch main && git pull
       git tag v0.1.0
       git push origin v0.1.0

4. Watch the *Release* workflow. Then install your package into a fresh environment:

   .. code-block:: bash

       uv venv .venv-testpypi
       uv pip install --python .venv-testpypi numpy matplotlib
       uv pip install --python .venv-testpypi --no-deps \
           --index-url https://test.pypi.org/simple/ tsc-montecarlo-<your-github-user>

No password or token was involved. TestPyPI trusts this specific workflow in this
specific repository (*Trusted Publishing*).

Exercise 8 — Contribute upstream: the Hall of Fame (10 min)
------------------------------------------------------------

In class, **fork** the course repository. Name the fork ``tsc-github-fork`` so your
template copy and fork can coexist. Add your name under TSC 2026/2027 in the
:doc:`hall_of_fame` with a pull request to upstream ``main``. The checks will run,
we will review it, and after the merge your name appears on the course website.
