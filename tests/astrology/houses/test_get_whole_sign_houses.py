from astrology.houses import get_whole_sign_houses

import pytest

# python -m pytest tests/astrology/houses/test_get_whole_sign_houses.py -v

@pytest.mark.parametrize(
    "ascendant, expected",
    [
        (17, (0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330)),
        (47.83, (30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330, 0)),
        (90, (90, 120, 150, 180, 210, 240, 270, 300, 330, 0, 30, 60)),
        (256, (240, 270, 300, 330, 0, 30, 60, 90, 120, 150, 180, 210)),
        (359.99, (330, 0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300)),
        (0, (0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330)),
        (306.491696, (300, 330, 0, 30, 60, 90, 120, 150, 180, 210, 240, 270))
    ]
)

def test_get_whole_sign_houses(ascendant, expected):
    houses_longitudes = get_whole_sign_houses(ascendant)
    assert houses_longitudes == expected