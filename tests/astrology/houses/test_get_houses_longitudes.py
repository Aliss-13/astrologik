import astrology.houses
from astrology.houses import get_houses_longitudes

import pytest

# python -m pytest tests/astrology/houses/test_get_houses_longitudes.py -v

# Pour simuler la NASA, pytest propose un outil appelé monkeypatch.
# Il permet de remplacer temporairement une fonction par une autre pendant un test, sans modifier ton véritable programme.

def test_get_houses_longitudes_equal_houses(monkeypatch):
    received_arguments = []
    fake_houses_longitudes = (0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330)

    def fake_get_equal_houses(ascendant):
        received_arguments.append(ascendant)
        return fake_houses_longitudes

    monkeypatch.setattr(
        astrology.houses,
        "get_equal_houses",
        fake_get_equal_houses
    )

    # Argument	                Rôle
    # astrology.houses	        Module dans lequel effectuer le remplacement
    # "get_equal_houses"	    Nom de la fonction à remplacer
    # fake_get_equal_houses	    Fonction de remplacement

    ascendant = 0
    ic = None
    descendant = None
    mc = None
    local_sidereal_angle = None
    latitude = None
    mean_obliquity = None

    houses_longitudes = get_houses_longitudes(ascendant, ic, descendant, mc, local_sidereal_angle, latitude, mean_obliquity, choice="2")
    assert houses_longitudes == fake_houses_longitudes
    assert received_arguments == [0]


def test_get_houses_longitudes_porphyre(monkeypatch):
    received_arguments = []
    fake_houses_longitudes = (210, 230, 250, 270, 310, 350, 30, 50, 70, 90, 130, 170)

    def fake_get_porphyre_houses(ascendant, ic, descendant, mc):
        received_arguments.append((ascendant, ic, descendant, mc))
        return fake_houses_longitudes

    monkeypatch.setattr(
        astrology.houses,
        "get_porphyre_houses",
        fake_get_porphyre_houses
    )

    ascendant = 210
    ic = 270
    descendant = 30
    mc = 90
    local_sidereal_angle = None
    latitude = None
    mean_obliquity = None

    houses_longitudes = get_houses_longitudes(ascendant, ic, descendant, mc, local_sidereal_angle, latitude, mean_obliquity, choice="3")
    assert houses_longitudes == fake_houses_longitudes
    assert received_arguments == [(210, 270, 30, 90)]


def test_get_houses_longitudes_placidus(monkeypatch):
    received_arguments = []
    fake_houses_longitudes = (210, 230, 250, 270, 310, 350, 30, 50, 70, 90, 130, 170)

    def fake_get_placidus_houses(ascendant, ic, descendant, mc, local_sidereal_angle, latitude, mean_obliquity, max_iterations):
        received_arguments.append((ascendant, ic, descendant, mc, local_sidereal_angle, latitude, mean_obliquity, max_iterations))
        return fake_houses_longitudes

    monkeypatch.setattr(
        astrology.houses,
        "get_placidus_houses",
        fake_get_placidus_houses
    )

    ascendant = 210
    ic = 270
    descendant = 30
    mc = 90
    local_sidereal_angle = 1.5
    latitude = 45
    mean_obliquity = 23.44

    houses_longitudes = get_houses_longitudes(ascendant, ic, descendant, mc, local_sidereal_angle, latitude, mean_obliquity, max_iterations=150, choice="1")
    assert houses_longitudes == fake_houses_longitudes
    assert received_arguments == [(210, 270, 30, 90, 1.5, 45, 23.44, 150)]


def test_get_houses_longitudes_whole_sign_houses(monkeypatch):
    received_arguments = []
    fake_houses_longitudes = (0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330)

    def fake_get_whole_sign_houses(ascendant):
        received_arguments.append(ascendant)
        return fake_houses_longitudes

    monkeypatch.setattr(
        astrology.houses,
        "get_whole_sign_houses",
        fake_get_whole_sign_houses
    )

    ascendant = 47.83
    ic = None
    descendant = None
    mc = None
    local_sidereal_angle = None
    latitude = None
    mean_obliquity = None

    houses_longitudes = get_houses_longitudes(ascendant, ic, descendant, mc, local_sidereal_angle, latitude, mean_obliquity, choice="4")
    assert houses_longitudes == fake_houses_longitudes
    assert received_arguments == [47.83]


@pytest.mark.parametrize("choice", [None, "5", "abc", ""])
def test_get_houses_longitudes_invalid_choice(choice):

    ascendant = None
    ic = None
    descendant = None
    mc = None
    local_sidereal_angle = None
    latitude = None
    mean_obliquity = None

    houses_longitudes = get_houses_longitudes(ascendant, ic, descendant, mc, local_sidereal_angle, latitude, mean_obliquity, choice=choice)
    assert houses_longitudes is None
