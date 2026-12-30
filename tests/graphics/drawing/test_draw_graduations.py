import math
import pytest

from graphics.drawing import draw_graduations
from graphics.style import ChartStyle


# python -m pytest tests/graphics/drawing/test_draw_graduations.py -v

def test_draw_graduations_creates_expected_artists(ax):

    # Arrange
    chart_style = ChartStyle()

    # Act
    draw_graduations(ax, chart_style)

    # Assert
    assert len(ax.lines) == 360
    assert len(ax.texts) == 0
    assert len(ax.collections) == 0


def test_draw_graduations_angular_coordinates(ax):

    # Arrange
    chart_style = ChartStyle()
    angles = []

    for degree in range(360):
        angle = math.radians(degree)
        angles.append(angle)

    # Act
    draw_graduations(ax, chart_style)

    # Assert
    assert len(ax.lines) == 360

    for line, angle in zip(ax.lines, angles, strict=True):
        assert line.get_xdata() == pytest.approx([angle, angle])


@pytest.mark.parametrize(
    "degree, length_attribute",
    [
        (0, "graduation_length_30"),
        (1, "graduation_length_1"),
        (5, "graduation_length_5"),
        (10, "graduation_length_10"),
        (15, "graduation_length_5"),
        (20, "graduation_length_10"),
        (30, "graduation_length_30"),
        (330, "graduation_length_30"),
        (359, "graduation_length_1"),
    ]
)
def test_draw_graduations_radial_coordinates(ax, degree, length_attribute):

    # Arrange

    chart_style = ChartStyle(
        outer_radius=1.5,
        zodiac_inner_radius=1.2,
        graduation_inner_radius=1.1
    )

    length = getattr(chart_style, length_attribute)
    # attribute = "zodiac_inner_radius"
    # radius = getattr(chart_style, attribute)
    # Python va lire le contenu de la variable attribute, puis rechercher l'attribut portant ce nom dans l'objet chart_style.

    # Act
    draw_graduations(ax, chart_style)

    # Assert
    assert ax.lines[degree].get_ydata() == pytest.approx(
        [chart_style.zodiac_inner_radius - length, chart_style.zodiac_inner_radius])


def test_draw_graduations_style(ax):

    # Arrange
    chart_style = ChartStyle(
        graduation_color="purple",
        graduation_linewidth=2.5
    )

    # Act
    draw_graduations(ax, chart_style)

    # Assert
    assert len(ax.lines) == 360

    for line in ax.lines:
        assert line.get_color() == chart_style.graduation_color
        assert line.get_linewidth() == chart_style.graduation_linewidth