from astronomy.coordinates import get_nocturnal_semi_arc

import pytest

# python -m pytest tests/astrology/houses/test_get_nocturnal_semi_arc.py -v

# -s affiche les print

@pytest.mark.parametrize(
    "diurnal_semi_arc, expected",
    [
        (90, 90),
        (90, 90),
        (180, 0),
        (0, 180)
    ]
)

def test_get_nocturnal_semi_arc(diurnal_semi_arc, expected):
    nocturnal_semi_arc = get_nocturnal_semi_arc(diurnal_semi_arc)
    assert nocturnal_semi_arc == pytest.approx(expected)