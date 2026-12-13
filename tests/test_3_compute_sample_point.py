import pytest


@pytest.mark.parametrize("point,expected", [
    ((0, 0), None),
    ((0.5, 2.5), 1),
    ((0.75, 3), 1),
])
def test_compute_sample_point(area_rectangle, f, g, point, expected):
    """A point inside the region returns f(x, y); a point outside returns None."""
    assert area_rectangle._compute_sample(point, f=f, g=g) == expected
