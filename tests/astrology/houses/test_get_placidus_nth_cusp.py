from astrology.houses import get_placidus_nth_cusp
import pytest
import math

# python -m pytest tests/astrology/houses/test_get_placidus_nth_cusp.py -v

@pytest.mark.parametrize(
    "start, end, semi_arc_factor, expected",
    [
        (0, 90, 1, 30),
        (0, 90, 2, 60),
        (270, 0, -1, 330),
        (270, 0, -2, 300)
    ]
)

def test_get_placidus_nth_cusp_simple(start, end, semi_arc_factor, expected):
    result = get_placidus_nth_cusp(start, end, math.radians(0), 0, 0, semi_arc_factor, 100)
    assert result == pytest.approx(expected, abs=1e-6, rel=0)



@pytest.mark.parametrize(
    "start, end, local_sidereal_angle, latitude, mean_obliquity, semi_arc_factor, max_iterations, expected",
    [
        (53.81497146940319, 150.79404395956593, math.radians(51.43526896702645), 45, 23.44, 1, 100, 90), # cuspide XI MC ASC
        (13.984519099930356, 121.70254768677479, math.radians(12.870537934053), 45, 23.44, 2, 100, 90), # cuspide XII MC ASC
        (29.205956040434387, 126.18502853059725, math.radians(128.564731032974), 45, 23.44, -1, 100, 90), # cuspide IX DSC MC
        (58.29745231322522, 166.01548090006963, math.radians(167.129462065947), 45, 23.44, -2, 100, 90), # cuspide VIII DSC MC
        (300, 30, math.radians(300), 0, 0, 1, 100, 330) # cuspide XI MC ASC avec passage par 0
    ]
)

def test_get_placidus_nth_cusp(start, end, local_sidereal_angle, latitude, mean_obliquity, semi_arc_factor, max_iterations, expected):
    result = get_placidus_nth_cusp(start, end, local_sidereal_angle, latitude, mean_obliquity, semi_arc_factor, max_iterations)
    assert result == pytest.approx(expected, abs=1e-6, rel=0)


@pytest.mark.parametrize(
    "latitude",
    [80, -80, 66.56, -66.56] # latitudes polaires
)

def test_get_placidus_nth_cusp_polar_latitudes(latitude):

    with pytest.raises(ValueError, match="Le système Placidus n'est pas défini aux latitudes polaires."):
        get_placidus_nth_cusp(190, 100, math.radians(100), latitude, 23.44, 1, max_iterations=100)


def test_get_placidus_nth_cusp_no_convergence():
    with pytest.raises(RuntimeError, match="La dichotomie n'a pas convergé."):
        get_placidus_nth_cusp(90, 0, math.radians(0), 0, 0, 1, max_iterations=1)



