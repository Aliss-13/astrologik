import math
import pytest

from graphics.geometry import (
    get_theta_offset,
    get_chart_angles,
    get_circle_angles
)

# python -m pytest tests/graphics/test_graphics_geometry.py -v


@pytest.mark.parametrize(
    "ascendant, expected",
    [
        (30, 150),
        (90, 90),
        (0, 180),
        (180, 0),
        (270, -90),
        (359, -179),
        (None, 180)
    ]
)

def test_get_theta_offset(ascendant, expected):

    result = get_theta_offset(ascendant)
    assert result == expected


@pytest.mark.parametrize(
    "ascendant, descendant, medium_coeli, imum_coeli, expected",
    [
        (30, 210, 120, 300, {
                                "ASC": (1/6) * math.pi,
                                "DESC": (7/6) * math.pi,
                                "MC": (2/3) * math.pi,
                                "IC": (5/3) * math.pi
                            }
        ),

        (45, 225, 135, 315, {
                                "ASC": (1/4) * math.pi,
                                "DESC": (5/4) * math.pi,
                                "MC": (3/4) * math.pi,
                                "IC": (7/4) * math.pi
                            }
        ),

        (0, 180, 90, 270, {
                                "ASC": 0,
                                "DESC": math.pi,
                                "MC": (1/2) * math.pi,
                                "IC": (3/2) * math.pi
                            }
        ),

        (180, 0, 270, 90, {
                                "ASC": math.pi,
                                "DESC": 0,
                                "MC": (3/2) * math.pi,
                                "IC": (1/2) * math.pi
                            }
        ),

        (90, 270, 0, 180, {
                                "ASC": (1/2) * math.pi,
                                "DESC": (3/2) * math.pi,
                                "MC": 0,
                                "IC": math.pi
                            }
        ),

        (270, 90, 180, 0, {
                                "ASC": (3/2) * math.pi,
                                "DESC": (1/2) * math.pi,
                                "MC": math.pi,
                                "IC": 0
                            }
        )
    ]
)


def test_get_chart_angles(ascendant, descendant, medium_coeli, imum_coeli, expected):

    chart_angles = get_chart_angles(ascendant, descendant, medium_coeli, imum_coeli)
    assert chart_angles == pytest.approx(expected)
    # pytest.approx() sait également comparer les valeurs numériques de deux dictionnaires.


@pytest.mark.parametrize(
    "ascendant, descendant",
    [
        (None, None),
        (180, None),
        (None, 180)
    ]
)

def test_get_chart_angles_missing_ascendant_or_descendant(ascendant, descendant):

    medium_coeli = 90
    imum_coeli = 270

    chart_angles = get_chart_angles(ascendant, descendant, medium_coeli, imum_coeli)

    assert chart_angles == pytest.approx({"MC": (1/2) * math.pi, "IC": (3/2) * math.pi})


def test_get_circle_angles_structure():

    angles = get_circle_angles()

    assert type(angles) is list
    assert len(angles) == 361
    assert angles[0] == 0
    assert angles[-1] == pytest.approx(2 * math.pi) # [-1] est l'index du dernier élément de la liste


def test_get_circle_angles_regular_spacing():

    angles = get_circle_angles()
    expected_spacing = math.pi / 180

    for index in range(1, len(angles)):
        spacing = angles[index] - angles[index - 1]
        assert spacing == pytest.approx(expected_spacing)
