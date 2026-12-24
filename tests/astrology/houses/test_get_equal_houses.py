from astrology.houses import get_equal_houses

import pytest

# python -m pytest tests/astrology/houses/test_get_equal_houses.py -v

@pytest.mark.parametrize(
    "ascendant, i, expected",
    [
        (350, 1, 20),
        (350, 0, 350),
        (350, 11, 320)
    ]
)

def test_get_equal_houses(ascendant, i, expected):
    houses_longitudes = get_equal_houses(ascendant)
    assert houses_longitudes[i] == expected


@pytest.mark.parametrize(
    "ascendant, expected",
    [
        (350, (350, 20, 50, 80, 110, 140, 170, 200, 230, 260, 290, 320)),
        (306.491696, (306.491696, 336.491696, 6.491696, 36.491696, 66.491696, 96.491696, 126.491696, 156.491696, 186.491696, 216.491696, 246.491696, 276.491696))
    ]
)

def test_houses_longitudes(ascendant, expected):
    houses_longitudes = get_equal_houses(ascendant)
    assert houses_longitudes == pytest.approx(expected)


