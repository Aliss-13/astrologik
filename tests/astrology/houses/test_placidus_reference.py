import pytest
import json
import math
from pathlib import Path

from astrology.geometry import angular_distance
from astrology.houses import get_placidus_houses
from astronomy.coordinates import get_ascendant_and_descendant, get_medium_coeli_and_imum_coeli


# python -m pytest tests/astrology/houses/test_placidus_reference.py -v

tests_root = Path(__file__).resolve().parents[2] # équivalent à path.parent.parent.parent (0, 1, 2)
reference_path = tests_root / "fixtures" / "placidus_reference.json"

with open(reference_path, "r", encoding="utf-8") as file:
    references = json.load(file)

@pytest.mark.parametrize("reference", references)

def test_placidus_reference(reference):

    armc = reference["armc"]
    latitude = reference["latitude"]
    mean_obliquity = reference["mean_obliquity"]
    expected_cusps = reference["cusps"]

    local_sidereal_angle = math.radians(armc)

    asc, desc = get_ascendant_and_descendant(local_sidereal_angle, latitude, mean_obliquity)
    mc, ic = get_medium_coeli_and_imum_coeli(local_sidereal_angle, mean_obliquity)
    houses = get_placidus_houses(asc, ic, desc, mc, local_sidereal_angle, latitude, mean_obliquity, max_iterations=100)

    result = tuple(angular_distance(swiss, astrologik) for swiss, astrologik in zip(expected_cusps, houses, strict=True))
    assert result == pytest.approx((0,)*12, abs=1e-6, rel=0)
