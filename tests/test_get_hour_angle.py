from astronomy.coordinates import get_hour_angle
import pytest
import math

# python -m pytest tests/test_get_hour_angle.py -v

@pytest.mark.parametrize(
    "local_sidereal_angle, right_ascension, expected",
    # radians, degrés, degrés
    [
        (math.radians(120), 90, 30),
        (math.radians(90), 120, -30),
        (math.radians(10), 350, 20),
        (math.radians(350), 10, -20),
        (math.radians(90), 90, 0),
        (math.radians(180), 0, -180),
        (math.radians(0), 180, -180),
        (math.radians(0), 0, 0),
    ]
)

def test_get_hour_angle(local_sidereal_angle, right_ascension, expected):
    result = get_hour_angle(local_sidereal_angle, right_ascension)
    assert result == pytest.approx(expected)