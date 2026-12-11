Tutorial: a reproducible research repository
============================================

These are the hands-on exercises of the TSC lecture on GitHub. They all use this
repository as a test bench: the Monte Carlo integrator is small on purpose, so we can
focus on the *workflow* around the code.

By the end you will have your own repository with a locked environment, tests that run
on every pull request, a documentation website, a paper draft and a package on TestPyPI.
Every change will have reached ``main`` through **issue → branch → pull request → checks → review → merge**.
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
   Call it e.g. ``tsc-github``. (A template gives you a fresh copy with all the workflows,
   but without the history. A *fork*, which we use in exercise 8, stays linked to the original.)
2. Clone it and build the environment:

   .. code-block:: bash

       git clone https://github.com/<you>/tsc-github.git
       cd tsc-github
       uv sync
       uv run pytest

3. In **Settings → Pages**, set *Source* to **GitHub Actions**.
4. In the **Actions** tab, check that the *CI* and *Docs* workflows ran.
   Then open ``https://<you>.github.io/tsc-github/``. That is your documentation website.

✅ You have a repository, a working environment, green checks and a website.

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

5. Ask your neighbour to run ``git clone`` and ``uv sync`` on your repository, then run the script.
   They should get your number.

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

1. **Settings → Rules → Rulesets → New branch ruleset**. Target the default branch and enable:

   - *Require a pull request before merging*, with 1 required approval
   - *Require status checks to pass*, adding the *CI* test jobs
   - *Block force pushes*

2. Try ``git push`` directly to ``main``. It is rejected.
3. Open a pull request that breaks a test on purpose (e.g. change the expected area to 3).
   The merge button stays blocked until the check turns green.

From now on, nothing reaches ``main`` unless the tests pass and a person approved it.

Exercise 6 — Write the paper on a branch (10 min)
-------------------------------------------------

1. ``git switch -c paper`` and edit ``paper/paper.md``: add yourself as an author and
   write one sentence in the *Statement of need*. Add a reference to ``paper/paper.bib`` and cite it.
2. Push the branch and open a **draft** pull request.
3. When the *Paper draft* workflow finishes, download the PDF from the run's **Artifacts**.

Your co-authors can now review the text line by line, exactly like code.
This is how papers are submitted to the `Journal of Open Source Software <https://joss.theoj.org>`_.

Exercise 7 — Release to TestPyPI (15 min)
-----------------------------------------

1. Package names are global, so in ``pyproject.toml`` rename the project to
   ``tsc-montecarlo-<your-github-user>``. Merge this change through a pull request.
2. On `test.pypi.org <https://test.pypi.org>`_: **Account settings → Publishing → Add a pending publisher**.
   Use your GitHub user and repository, workflow ``release.yml``, environment ``testpypi``.
3. Tag and push. The version number is read from the tag:

   .. code-block:: bash

       git switch main && git pull
       git tag v0.1.0
       git push origin v0.1.0

4. Watch the *Release* workflow. Then, in a fresh environment, install your package:

   .. code-block:: bash

       uv venv /tmp/try && source /tmp/try/bin/activate
       uv pip install -i https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ \
           tsc-montecarlo-<your-github-user>

No password or token was involved. TestPyPI trusts this specific workflow in this
specific repository (*Trusted Publishing*).

Exercise 8 — Contribute upstream: the Hall of Fame (10 min)
------------------------------------------------------------

Finally, contribute to someone else's project. **Fork** the course repository
and add your name to the :doc:`hall_of_fame` with a pull request. The checks will run,
we will review it, and after the merge your name appears on the course website.
