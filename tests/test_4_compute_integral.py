from pytest import approx


def test_integral_rectangle(area_rectangle, f, g):
    """The area of the 1 x 2 rectangle should be 2, within +/- 0.2."""
    area_rectangle.generate_points(n=3000)
    area_rectangle.f = f
    area_rectangle.g = g
    assert area_rectangle.compute_integral() == approx(2, abs=0.2)
