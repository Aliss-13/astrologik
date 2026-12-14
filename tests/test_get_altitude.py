from astronomy.coordinates import get_altitude

import pytest

# python -m pytest tests/test_get_altitude.py -v

@pytest.mark.parametrize(
    "latitude, declination, hour_angle, expected",
    [
        (0, 0, 0, 90),
        (0, 0, 90, 0),
        (0, 0, -90, 0),
        (0, 0, 180, -90),
        (0, 0, 45, 45),
        (0, 0, -45, 45),
        (30, 0, 0, 60),
        (45, 0, 0, 45),
        (60, 0, 0, 30),
        (-45, 0, 0, 45),
        (45, 45, 0, 90),
        (45, 30, 0, 75),
        (45, -30, 0, 15),
        (45, -45, 0, 0),
        (-45, 45, 0, 0),
        (-45, -45, 0, 90),
        (30, 30, 90, 14.4775121859),
        (30, 30, -90, 14.4775121859),
        (30, -30, 90, -14.4775121859),
        (30, 30, 180, -30)
    ]
)

def test_get_altitude(latitude, declination, hour_angle, expected):
    altitude = get_altitude(latitude, declination, hour_angle)
    assert altitude == pytest.approx(expected)