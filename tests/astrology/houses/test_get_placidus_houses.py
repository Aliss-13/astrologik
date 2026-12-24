from astrology.houses import get_placidus_houses
import pytest
import math

# python -m pytest tests/astrology/houses/test_get_placidus_houses.py -v

@pytest.mark.parametrize(
    "ascendant, ic, descendant, mc, local_sidereal_angle, latitude, mean_obliquity, max_iterations, expected",
    [
        (0, 90, 180, 270, math.radians(270), 0, 0, 100, (0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330)),
        (90, 180, 270, 0, math.radians(0), 0, 0, 100, (90, 120, 150, 180, 210, 240, 270, 300, 330, 0, 30, 60))
    ]
)

def test_get_placidus_houses(ascendant, ic, descendant, mc, local_sidereal_angle, latitude, mean_obliquity, max_iterations, expected):
    result = get_placidus_houses(ascendant, ic, descendant, mc, local_sidereal_angle, latitude, mean_obliquity, max_iterations)
    assert result == pytest.approx(expected, abs=1e-6, rel=0)
    assert type(result) is tuple