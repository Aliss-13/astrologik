from astrology.houses import get_placidus_11th_cusp
import pytest
import math
import astrology.houses

# python -m pytest tests/test_get_placidus_11th_cusp.py -v

@pytest.mark.parametrize(
    "ascendant, mc, local_sidereal_angle, latitude, mean_obliquity, expected",
    [
        (90, 0, math.radians(0), 0, 0, 30),
        (30, 300, math.radians(300), 0, 0, 330),
        (150.79404395956593, 53.81497146940319, math.radians(51.43526896702645), 45, 23.44, 90)
    ]
)

def test_get_placidus_11th_cusp(ascendant, mc, local_sidereal_angle, latitude, mean_obliquity, expected):
    result = get_placidus_11th_cusp(ascendant, mc, local_sidereal_angle, latitude, mean_obliquity)
    assert result == pytest.approx(expected, abs=1e-6, rel=0)


@pytest.mark.parametrize(
    "first_residual, second_residual, expected",
    [
        (0, -20, 100),
        (20, 0, 190),
    ]
)

def test_get_placidus_11th_cusp_bounds(first_residual, second_residual, expected, monkeypatch):

    values = iter([first_residual, second_residual])

    def fake_residual(ecliptic_longitude, local_sidereal_angle, latitude, mean_obliquity):
        return next(values)
        
    monkeypatch.setattr(astrology.houses, "get_placidus_11th_cusp_residual", fake_residual)
    result = get_placidus_11th_cusp(190, 100, math.radians(100), 0, 0)
    assert result == expected


@pytest.mark.parametrize(
    "first_residual, second_residual",
    [
        (10, 20),
        (-10, -20),
    ]
)

def test_get_placidus_11th_cusp_invalid_interval(first_residual, second_residual, monkeypatch):
    
    values = iter([first_residual, second_residual])
    
    def fake_residual(ecliptic_longitude, local_sidereal_angle, latitude, mean_obliquity):
        return next(values)
        
    monkeypatch.setattr(astrology.houses, "get_placidus_11th_cusp_residual", fake_residual)

    with pytest.raises(ValueError, match="L'intervalle initial n'encadre pas une racine."):
        get_placidus_11th_cusp(190, 100, math.radians(100), 0, 0)



@pytest.mark.parametrize(
    "latitude",
    [80, -80, 66.56, -66.56]
)

def test_get_placidus_11th_cusp_polar_latitudes(latitude):
    
    with pytest.raises(ValueError, match="Le système Placidus n'est pas défini aux latitudes polaires."):
        get_placidus_11th_cusp(190, 100, math.radians(100), latitude, 23.44)



def test_get_placidus_11th_cusp_exact_root(monkeypatch):
    
    values = iter([20, -20, 0])
    
    def fake_residual(ecliptic_longitude, local_sidereal_angle, latitude, mean_obliquity):
        return next(values)
        
    monkeypatch.setattr(astrology.houses, "get_placidus_11th_cusp_residual", fake_residual)
    result = get_placidus_11th_cusp(190, 100, math.radians(100), 0, 0)
    assert result == 145


def test_get_placidus_11th_cusp_no_convergence():
    with pytest.raises(RuntimeError, match="La dichotomie n'a pas convergé."):
        get_placidus_11th_cusp(90, 0, math.radians(0), 0, 0, max_iterations=1)