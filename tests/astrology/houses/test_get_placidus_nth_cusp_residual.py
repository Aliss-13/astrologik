from astrology.houses import get_placidus_nth_cusp_residual
import pytest
import math

# python -m pytest tests/astrology/houses/test_get_placidus_nth_cusp_residual.py -v

@pytest.mark.parametrize(
    "ecliptic_longitude, local_sidereal_angle, latitude, mean_obliquity, semi_arc_factor, expected",
    [
        (0, math.radians(330), 0, 23.44, 1, 0), # 11th cusp
        (0, math.radians(320), 0, 23.44, 1, -10), # 11th cusp
        (0, math.radians(340), 0, 23.44, 1, 10), # 11th cusp
        (90, math.radians(60), 45, 23.44, 1, 8.564731), # 11th cusp
        (0, math.radians(330), 0, 23.44, 2, 30), # 12th cusp
        (0, math.radians(330), 0, 23.44, -1, -60), # 9th cusp
        (0, math.radians(330), 0, 23.44, -2, -90) # 8th cusp
    ]
)

def test_get_placidus_nth_cusp_residual(ecliptic_longitude, local_sidereal_angle, latitude, mean_obliquity, semi_arc_factor, expected):
    result = get_placidus_nth_cusp_residual(ecliptic_longitude, local_sidereal_angle, latitude, mean_obliquity, semi_arc_factor)
    assert result == pytest.approx(expected, abs=1e-6, rel=0)


@pytest.mark.parametrize("semi_arc_factor", [1.0, True, "1", None])
def test_invalid_semi_arc_factor_type(semi_arc_factor):
    with pytest.raises(TypeError, match="Le facteur du semi-arc doit être un entier."):
        get_placidus_nth_cusp_residual(0, math.radians(330), 0, 23.44, semi_arc_factor)


@pytest.mark.parametrize("semi_arc_factor", [3, -3, 0])
def test_invalid_semi_arc_factor_value(semi_arc_factor):
    with pytest.raises(ValueError, match="Le facteur du semi-arc doit être égal à -2, -1, 1 ou 2."):
        get_placidus_nth_cusp_residual(0, math.radians(330), 0, 23.44, semi_arc_factor)