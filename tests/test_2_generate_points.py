def test_generate_points(area_rectangle):
    """Generate 100 points and check that both coordinate arrays have length 100."""
    area_rectangle.generate_points(n=100)

    assert len(area_rectangle.x) == 100
    assert len(area_rectangle.y) == 100
