import pytest
from graphics.drawing import draw_circles
from graphics.style import ChartStyle
from graphics.geometry import get_circle_angles


# python -m pytest tests/graphics/drawing/test_draw_circles.py -v

def test_draw_circles_creates_expected_artists(ax):

    # Arrange
    chart_style = ChartStyle()

    # Act
    draw_circles(ax, chart_style)

    # Assert
    assert len(ax.lines) == 5       # Collection des lignes
    assert len(ax.texts) == 0       # Collection des textes
    assert len(ax.collections) == 0 # Collection contenant notamment les nuages de points


def test_draw_circles_angular_coordinates(ax):

    # Arrange
    chart_style = ChartStyle()

    # Act
    draw_circles(ax, chart_style)
    angles = get_circle_angles()

    # Assert
    assert len(ax.lines) == 5       # Collection des lignes


    # Vérifier les coordonnées angulaires
    for line in ax.lines:
        assert line.get_xdata() == pytest.approx(angles)


def test_draw_circles_radius_coordinates(ax):

    chart_style = ChartStyle(
        outer_radius=1.5,
        zodiac_inner_radius=1.2,
        graduation_inner_radius=1.1,
        houses_inner_radius=0.9,
        planet_radius=0.6,
        central_radius=0.3
    )

    # Act
    draw_circles(ax, chart_style)

    # Assert
    assert len(ax.lines) == 5       # Collection des lignes

    radii = [chart_style.central_radius,
             chart_style.houses_inner_radius,
             chart_style.graduation_inner_radius,
             chart_style.zodiac_inner_radius,
             chart_style.outer_radius
             ]

    # Vérifier les coordonnées radiales
    for line, radius in zip(ax.lines, radii, strict=True):
        assert line.get_ydata() == pytest.approx([radius] * 361)

    # ------------------------------- zip() -------------------------------------------------
    # letters = ["A", "B", "C"]
    # numbers = [1, 2, 3]

    # for letter, number in zip(letters, numbers):
    #   print(letter, number)

    # A 1
    # B 2
    # C 3

    # strict=True -- Depuis Python 3.10, nous pouvons demander à zip() de lever une exception
    # si les collections n'ont pas la même longueur.
    # ----------------------------------------------------------------------------------------

def test_draw_circles_color_and_linewidth(ax):

    chart_style = ChartStyle(
        outer_radius_linewidth=5.0,
        outer_radius_color="orange",
        zodiac_inner_radius_linewidth=4.0,
        zodiac_inner_radius_color="purple",
        graduation_inner_radius_linewidth=3.0,
        graduation_inner_radius_color="green",
        houses_inner_radius_linewidth=2.0,
        houses_inner_radius_color="blue",
        central_radius_linewidth=1.0,
        central_radius_color="red"
    )

    # Act
    draw_circles(ax, chart_style)

    # Assert
    assert len(ax.lines) == 5       # Collection des lignes

    colors = [chart_style.central_radius_color,
             chart_style.houses_inner_radius_color,
             chart_style.graduation_inner_radius_color,
             chart_style.zodiac_inner_radius_color,
             chart_style.outer_radius_color
             ]

    linewidths = [chart_style.central_radius_linewidth,
                chart_style.houses_inner_radius_linewidth,
                chart_style.graduation_inner_radius_linewidth,
                chart_style.zodiac_inner_radius_linewidth,
                chart_style.outer_radius_linewidth
                ]

    # Vérifier les couleurs et les épaisseurs des cercles
    for line, color, linewidth in zip(ax.lines, colors, linewidths, strict=True):
        assert line.get_color() == color
        assert line.get_linewidth() == linewidth