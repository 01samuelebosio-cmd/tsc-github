Installation
============

The recommended way: a locked, reproducible environment
--------------------------------------------------------

The repository ships a ``uv.lock`` file that pins the exact version of every
dependency. With `uv <https://docs.astral.sh/uv/>`_ installed:

.. code-block:: bash

    git clone https://github.com/lorenzoschena/montecarlo.git
    cd montecarlo
    uv sync              # creates .venv/ with exactly the locked versions
    uv run pytest        # runs the tests inside that environment

The classic way: venv + pip
---------------------------

.. code-block:: bash

    python -m venv .venv
    source .venv/bin/activate          # Windows: .venv\Scripts\activate
    python -m pip install -e .         # editable install of the package
    python -m pip install pytest

The ``-e`` flag makes an *editable install*: changes you make to the source are
seen immediately, without reinstalling. This route resolves the dependencies again,
so you may get newer versions than the ones in ``uv.lock``.
To reproduce the locked versions with pip, export them first:

.. code-block:: bash

    uv export --format requirements-txt --no-hashes > requirements.txt
    python -m pip install -r requirements.txt

From TestPyPI
-------------

Released versions are published to TestPyPI by the ``release`` workflow:

.. code-block:: bash

    pip install -i https://test.pypi.org/simple/ \
        --extra-index-url https://pypi.org/simple/ tscvki-montecarlo

(The extra index is needed because ``numpy`` and ``matplotlib`` live on the real PyPI.)
