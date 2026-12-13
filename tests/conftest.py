"""Shared test fixtures: a seeded integrator and a known region."""
import pytest

from montecarlo import MonteCarloIntegrator


def g_rectangle(x, y):
    """Level-set function of the rectangle [0, 1] x [2, 4] (area 2)."""
    return 1 if (0 <= x <= 1 and 2 <= y <= 4) else -1


def f_one(x, y):
    """Integrand equal to 1, so the integral is the area."""
    return 1


@pytest.fixture
def area_rectangle():
    """Seeded integrator whose bounding box is (-1, 2, 1, 5)."""
    return MonteCarloIntegrator(rectangle=(-1, 2, 1, 5), parallel=False, seed=8)


@pytest.fixture
def f():
    return f_one


@pytest.fixture
def g():
    return g_rectangle
