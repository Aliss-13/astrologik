import math
import pytest

from graphics.drawing import draw_planetary_positions
from graphics.style import ChartStyle
from matplotlib.colors import to_rgba

# python -m pytest tests/graphics/drawing/test_draw_planetary_positions.py -v


@pytest.fixture
def positions_for_test():

    positions = {
        "Soleil": 0.0,
        "Mars": 90.0,
        "Jupiter": 180.0
    }

    return positions

# -------------------------------------------------------------------------------------------
def test_draw_planetary_positions_creates_expected_artists(ax, positions_for_test):

    # Arrange
    chart_style = ChartStyle()

    # Act
    draw_planetary_positions(ax, positions_for_test, chart_style)

    # Assert
    assert len(ax.lines) == 9
    assert len(ax.texts) == 3
    assert len(ax.collections) == 0

# -------------------------------------------------------------------------------------------
def test_draw_planetary_positions_glyphs_order(ax, positions_for_test):

    # Arrange
    chart_style = ChartStyle()

    expected_glyphs = ["☉", "♂", "♃"]

    # Act
    draw_planetary_positions(ax, positions_for_test, chart_style)

    # Assert
    assert len(ax.texts) == 3       # Collection des textes

    labels = []

    for text in ax.texts:
        label = text.get_text()
        labels.append(label)

    assert labels == expected_glyphs

# -------------------------------------------------------------------------------------------
def test_draw_planetary_positions_glyphs_positions_without_collision(ax, positions_for_test):

    # Arrange
    chart_style = ChartStyle(
        outer_radius=2.0,
        zodiac_inner_radius=1.50,
        graduation_inner_radius=1.40,
        houses_inner_radius=1.20,
        planet_radius=1.0,
        central_radius=0.40
    )

    positions_rad = []

    for position in positions_for_test.values():
        position_rad = math.radians(position)
        positions_rad.append(position_rad)

    # Act
    draw_planetary_positions(ax, positions_for_test, chart_style)

    # Assert
    assert len(ax.texts) == 3       # Collection des textes

    for text, position_rad in zip(ax.texts, positions_rad, strict=True):
        position = text.get_position() # (angle_en_radians, rayon)
        assert position == pytest.approx((position_rad, chart_style.planet_radius))

# -------------------------------------------------------------------------------------------
def test_draw_planetary_positions_custom_style(ax, positions_for_test):

    # Arrange
    chart_style = ChartStyle(
        planets_colors={
            "Soleil": "purple",
            "Mars": "orange",
            "Jupiter": "green"
        },
        planet_fontsize=30,
        planet_marker_linewidth=2.5,
        glyph_bbox_facecolor="yellow",
        glyph_bbox_edgecolor="blue",
        glyph_bbox_pad=0.8
    )

    expected_colors = []

    for planet in positions_for_test:
        color = chart_style.planets_colors[planet]
        expected_colors.extend([color] * 3)

    # Act
    draw_planetary_positions(ax, positions_for_test, chart_style)

    # Assert
    assert len(ax.lines) == 9
    assert len(ax.texts) == 3

    for text in ax.texts:
        assert text.get_fontsize() == chart_style.planet_fontsize

        bbox = text.get_bbox_patch()
        assert bbox is not None
        assert bbox.get_facecolor() == pytest.approx(to_rgba(chart_style.glyph_bbox_facecolor))
        assert bbox.get_edgecolor() == pytest.approx(to_rgba(chart_style.glyph_bbox_edgecolor))

        pad = bbox.get_boxstyle().pad
        assert pad == round(chart_style.glyph_bbox_pad / chart_style.planet_fontsize, 2)
        # Matplotlib normalise le pad par rapport à la taille de police,
        # puis le formate avec deux décimales dans Text.set_bbox().

    for line in ax.lines:
        assert line.get_linewidth() == chart_style.planet_marker_linewidth

    for text, planet in zip(ax.texts, positions_for_test, strict=True):
        assert text.get_color() == chart_style.planets_colors[planet]

    for line, color in zip(ax.lines, expected_colors, strict=True):
        assert line.get_color() == color

# -------------------------------------------------------------------------------------------
def test_draw_planetary_positions_glyphs_positions_with_collision(ax):

    # Arrange
    chart_style = ChartStyle()

    positions = {
        "Soleil": 90.0,
        "Mars": 90.0
    }

    expected_positions = {
        "Soleil": 82.5,
        "Mars": 97.5
    }

    expected_positions_rad = []

    for expected_position in expected_positions.values():
        expected_position_rad = math.radians(expected_position)
        expected_positions_rad.append(expected_position_rad)

    # Act
    draw_planetary_positions(ax, positions, chart_style)

    # Assert
    assert len(ax.texts) == 2       # Collection des textes

    for text, expected_position_rad in zip(ax.texts, expected_positions_rad, strict=True):
        actual_position = text.get_position() # (angle_en_radians, rayon)
        assert actual_position == pytest.approx((expected_position_rad, chart_style.planet_radius))

# -------------------------------------------------------------------------------------------
def test_draw_planetary_positions_true_longitude_markers(ax):

    # Arrange
    chart_style = ChartStyle(
        outer_radius=2.0,
        zodiac_inner_radius=1.50,
        graduation_inner_radius=1.40,
        houses_inner_radius=1.20,
        planet_radius=1.0,
        central_radius=0.40
    )

    positions = {
        "Soleil": 90.0,
        "Mars": 90.0
    }

    angle_rad = math.pi / 2

    # Act
    draw_planetary_positions(ax, positions, chart_style)

    # Assert
    assert len(ax.lines) == 6

    markers = ax.lines[0:4:3]  # Sélection des repères extérieurs
    # markers = ax.lines[::3]
    # Cela signifie : partir du début, aller jusqu'à la fin et sélectionner un élément tous les trois.

    # Petit rappel sur le slicing
    # La syntaxe générale est : collection[start:stop:step]
    # start	Indice de départ inclus
    # stop	Indice de fin exclu
    # step	Pas entre les éléments

    assert len(markers) == 2

    for marker in markers:
        assert marker.get_xdata() == pytest.approx([angle_rad, angle_rad])
        assert marker.get_ydata() == pytest.approx(
            [chart_style.planet_arc_radius, chart_style.houses_inner_radius])

# -------------------------------------------------------------------------------------------
def test_draw_planetary_positions_marker_continuity(ax):

    # Arrange

    chart_style = ChartStyle(
        outer_radius=2.0,
        zodiac_inner_radius=1.50,
        graduation_inner_radius=1.40,
        houses_inner_radius=1.20,
        planet_radius=1.0,
        central_radius=0.40
    )

    positions = {
        "Soleil": 0.0,
        "Mars": 0.0
    }

    expected_display_positions = {
        "Soleil": 352.5,
        "Mars": 7.5
    }

    expected_arc_end_positions = {
        "Soleil": -7.5,
        "Mars": 7.5
    }

    # Valeur	              Soleil	 Mars
    # Longitude réelle	      0°	     0°
    # Déplacement signé	      −7,5°	     +7,5°
    # Longitude d'affichage	  352.5	     7.5     normalisée entre 0° et 360°.
    # Longitude de fin d'arc  -7.5	     7.5     peut être négative ou supérieure à 360° afin de parcourir le chemin le plus court.

    # Act
    draw_planetary_positions(ax, positions, chart_style)

    # Assert
    assert len(ax.lines) == 6

    arcs = ax.lines[1:5:3]  # Sélection des arcs

    # Chaque arc est constitué de 50 points en coordonnées polaires.
    # Propriété	                Soleil	            Mars
    # Nombre de points	        50	                50
    # Angle initial	            0°	                0°
    # Angle final	            −7,5°	            +7,5°
    # Rayon de chaque point	    planet_arc_radius	planet_arc_radius

    assert len(arcs) == 2

    # À l'intérieur de cette boucle, je te propose de vérifier cinq propriétés :
    # - Le nombre de coordonnées angulaires.
    # - Le nombre de coordonnées radiales.
    # - La valeur du premier angle. angles[0]
    # - La valeur du dernier angle. angles[-1]
    # - La valeur de chacun des 50 rayons.
    # Attention : expected_end est exprimé en degrés, tandis que angles contient des radians.

    for arc, expected_end in zip(arcs, expected_arc_end_positions.values(), strict=True):
        angles = arc.get_xdata()
        radii = arc.get_ydata()

        assert len(angles) == 50
        assert len(radii) == 50

        for radius in radii:
            assert radius == chart_style.planet_arc_radius

        assert angles[0] == pytest.approx(0.0)
        assert angles[-1] == pytest.approx(math.radians(expected_end))

    # Segment intérieur
    # Propriété	                 Soleil	                    Mars
    # Indice dans ax.lines	     2	                        5
    # Angle de départ	         352,5°	                    7,5°
    # Angle d'arrivée	         352,5°	                    7,5°
    # Rayon de départ	         planet_arc_radius	        planet_arc_radius
    # Rayon d'arrivée	         planet_marker_end_radius	planet_marker_end_radius

    inner_markers = ax.lines[2::3]

    assert len(inner_markers) == 2

    for marker, expected_longitude in zip(
        inner_markers,
        expected_display_positions.values(),
        strict=True
    ):
        expected_angle = math.radians(expected_longitude)

        assert marker.get_xdata() == pytest.approx([expected_angle, expected_angle])
        assert marker.get_ydata() == pytest.approx([chart_style.planet_arc_radius, chart_style.planet_marker_end_radius])