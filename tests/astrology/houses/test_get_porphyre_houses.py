from astrology.houses import get_porphyre_houses

import pytest

# python -m pytest tests/astrology/houses/test_get_porphyre_houses.py -v

@pytest.mark.parametrize(
    "ascendant, ic, descendant, mc, expected",
    [
        (210, 300, 30, 120, (210, 240, 270, 300, 330, 0, 30, 60, 90, 120, 150, 180)), # quadrants de 90°
        (210, 270, 30, 90, (210, 230, 250, 270, 310, 350, 30, 50, 70, 90, 130, 170)), # quadrants 60°/120°
        (210, 310, 30, 130, (210, 210 + 100/3, 210 + 200/3, 310, 310 + 80/3, 3 + 1/3, 30, 30 + 100/3, 30 + 200/3, 130, 130 + 80/3, 130 + 160/3)), # Quadrants de 100°/80° : pas non entiers (divisions par 3)
        (306.491696, 103.229030, 126.491696, 283.229030, (306.491696, 358.737474, 50.983252, 103.229030, 110.983252, 118.737474, 126.491696, 178.737474, 230.983252, 283.229030, 290.983252, 298.737474))
        # Configuration de Tromsø
    ]
)

def test_get_porphyre_houses(ascendant, ic, descendant, mc, expected):
    houses_longitudes = get_porphyre_houses(ascendant, ic, descendant, mc)
    assert houses_longitudes == pytest.approx(expected)


def test_get_porphyre_houses_type():
    houses_longitudes = get_porphyre_houses(210, 300, 30, 120)
    assert type(houses_longitudes) is tuple


def test_get_porphyre_houses_invalid_arcs():
    with pytest.raises(ValueError, match="Les arcs ne sont pas valides : calcul des longitudes des maisons impossible."):
        get_porphyre_houses(126.491696, 103.229030, 306.491696, 283.229030)


@pytest.mark.parametrize(
    "ascendant, ic, descendant, mc",
    [
        (90, 270, 270, 90),
        (90.00000000001, 270, 270, 90)
    ]
)

def test_get_porphyre_houses_arc_0(ascendant, ic, descendant, mc):
    with pytest.raises(ValueError, match="Présence d'un arc de valeur nulle : calcul des longitudes des maisons impossible."):
        get_porphyre_houses(ascendant, ic, descendant, mc)