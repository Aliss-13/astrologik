import math
import pytest

from graphics.drawing import draw_planetary_aspects
from graphics.style import ChartStyle

# python -m pytest tests/graphics/drawing/test_draw_planetary_aspects.py -v

@pytest.fixture
def positions_for_test():

    positions = {
        "Soleil": 0,
        "Mars": 90,
        "Jupiter": 180
    }

    return positions

@pytest.fixture
def aspects_for_test():

    aspects = [
        {
            "planet_1": "Soleil",
            "planet_2": "Mars",
            "aspect": "Carré",
            "distance": 90,
            "effective_orb": 0
        },

        {
            "planet_1": "Soleil",
            "planet_2": "Jupiter",
            "aspect": "Opposition",
            "distance": 180,
            "effective_orb": 0
        },

        {
            "planet_1": "Jupiter",
            "planet_2": "Mars",
            "aspect": "Carré",
            "distance": 90,
            "effective_orb": 0
        }
    ]

    return aspects

#-------------------------------------------------------------------------------------------------------------------------
def test_draw_planetary_aspects_creates_expected_artists(ax, aspects_for_test, positions_for_test):

    # Arrange
    chart_style = ChartStyle()

    # Act
    draw_planetary_aspects(ax, aspects_for_test, positions_for_test, chart_style)

    # Assert
    assert len(ax.lines) == 3
    assert len(ax.texts) == 0
    assert len(ax.collections) == 0


#-------------------------------------------------------------------------------------------------------------------------
def test_draw_planetary_aspects_expected_coordinates(ax, aspects_for_test, positions_for_test):

    # Arrange
    chart_style = ChartStyle(central_radius=0.3)

    sun_angle = 0
    mars_angle = math.pi / 2
    jupiter_angle = math.pi

    expected_angular_pairs = [
        [sun_angle, mars_angle],
        [sun_angle, jupiter_angle],
        [jupiter_angle, mars_angle]
        ]

    # Act
    draw_planetary_aspects(ax, aspects_for_test, positions_for_test, chart_style)

    # Assert
    assert len(ax.lines) == 3

    # Vérifier les coordonnées angulaires
    for line, expected_angular_pair in zip(ax.lines, expected_angular_pairs, strict=True):
        assert line.get_xdata() == pytest.approx(expected_angular_pair)

        # Vérifier les coordonnées radiales
        assert line.get_ydata() == pytest.approx([chart_style.central_radius, chart_style.central_radius])


#-------------------------------------------------------------------------------------------------------------------------
def test_draw_planetary_aspects_color_and_linewidth(ax, aspects_for_test, positions_for_test):

    chart_style = ChartStyle(
        aspects_colors={
            "Carré": "purple",
            "Opposition": "orange"
        },
        aspect_linewidth=2.5
    )

    # Act
    draw_planetary_aspects(ax, aspects_for_test, positions_for_test, chart_style)

    # Assert
    assert len(ax.lines) == 3       # Collection des lignes

    # Vérifier les couleurs et les épaisseurs des aspects
    for line, aspect in zip(ax.lines, aspects_for_test, strict=True):

        aspect_name = aspect["aspect"]
        expected_color = chart_style.aspects_colors[aspect_name] # expected_color = chart_style.aspects_colors[aspect["aspect"]]
        # dictionnaire_1["clé_1"]["clé_2"] -- On accède à un dictionnaire imbriqué dans un autre dictionnaire.
        # dictionnaire_1[dictionnaire_2["clé"]] -- On utilise la valeur du deuxième dictionnaire comme clé du premier.

        assert line.get_color() == expected_color
        assert line.get_linewidth() == chart_style.aspect_linewidth

#-------------------------------------------------------------------------------------------------------------------------
def test_draw_planetary_aspects_empty_aspects(ax, positions_for_test):

    # Arrange
    chart_style = ChartStyle()

    empty_aspects = []

    # Act
    draw_planetary_aspects(ax, empty_aspects, positions_for_test, chart_style)

    # Assert
    assert len(ax.lines) == 0
    assert len(ax.texts) == 0
    assert len(ax.collections) == 0