Reproducibility checklist
=========================

"Can someone else, or you in a year, rerun this and get the same number?"
This repository is set up so that the answer is yes. Each item below is a file
you can copy into your own research code.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - File
     - What it records or runs
   * - ``pyproject.toml``
     - The package name, its version source (git tags) and its *direct* dependencies.
   * - ``uv.lock``
     - Resolved dependency versions for supported Python versions and platforms. Use ``uv sync --locked``.
   * - ``tests/``
     - Known answers (the area of a rectangle is 2) that must keep holding after every change.
   * - ``.github/workflows/ci.yml``
     - Runs the tests on a clean machine, on Linux and Windows, for every pull request.
   * - ``.github/workflows/docs.yml``
     - Rebuilds this website from the docstrings whenever ``main`` changes.
   * - ``CITATION.cff``
     - Tells people (and GitHub's "Cite this repository" button) how to cite the code.
   * - ``paper/``
     - The LaTeX draft and bibliography. The ``paper.yml`` workflow builds the PDF on each push to ``main``.

Randomness
----------

Monte Carlo results depend on random numbers. Fix the seed when you need a
reproducible number, and report it together with the result:

.. code-block:: python

    integrator = MonteCarloIntegrator(rectangle=(0, 3, 2, 5), seed=8)

Tag what you publish
--------------------

When a figure or table goes into a paper, tag the commit that produced it
(``git tag v2027.1.0``) and cite that version. Archiving the release on
`Zenodo <https://zenodo.org>`_ gives it a DOI.
