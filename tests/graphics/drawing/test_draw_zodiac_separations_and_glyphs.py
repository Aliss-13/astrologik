import math
import pytest

from graphics.drawing import draw_zodiac_separations_and_glyphs
from graphics.style import ChartStyle
from matplotlib.colors import to_rgba

# import inspect
# from matplotlib.text import Text
# print(inspect.getsource(Text.set_bbox))



# python -m pytest tests/graphics/drawing/test_draw_zodiac_separations_and_glyphs.py -v

# 2. Coordonnées des séparations zodiacales
# 3. Contenu et ordre des glyphes
# 4. Positionnement des glyphes au centre des signes
# 5. Personnalisation du style

# -------------------------------------------------------------------------------------------
def test_draw_zodiac_separations_and_glyphs_creates_expected_artists(ax):

    # Arrange
    chart_style = ChartStyle()

    # Act
    draw_zodiac_separations_and_glyphs(ax, chart_style)

    # Assert
    assert len(ax.lines) == 12
    assert len(ax.texts) == 12
    assert len(ax.collections) == 0

# -------------------------------------------------------------------------------------------
def test_draw_zodiac_separations_and_glyphs_line_coordinates(ax):

    # Arrange
    chart_style = ChartStyle(
        outer_radius=1.5,
        zodiac_inner_radius=1.2
    )

    # Act
    draw_zodiac_separations_and_glyphs(ax, chart_style)

    # Assert
    assert len(ax.lines) == 12       # Collection des lignes

    angles_rad = []

    for degree in range(0, 331, 30):
        angle = math.radians(degree)
        angles_rad.append(angle)

    for line, angle in zip(ax.lines, angles_rad, strict=True):
        assert line.get_xdata() == pytest.approx([angle, angle])
        assert line.get_ydata() == pytest.approx([
            chart_style.zodiac_inner_radius,
            chart_style.outer_radius
        ])


# -------------------------------------------------------------------------------------------
def test_draw_zodiac_separations_and_glyphs_glyph_order(ax):

    # Arrange
    chart_style = ChartStyle()

    expected_glyphs = [
        "♈", "♉", "♊", "♋", "♌", "♍",
        "♎", "♏", "♐", "♑", "♒", "♓"]

    # Act
    draw_zodiac_separations_and_glyphs(ax, chart_style)

    # Assert
    assert len(ax.texts) == 12       # Collection des textes

    labels = []

    for text in ax.texts:
        label = text.get_text()
        labels.append(label)

    assert labels == expected_glyphs


# -------------------------------------------------------------------------------------------
def test_draw_zodiac_separations_and_glyphs_glyph_positions(ax):

    # Arrange
    chart_style = ChartStyle(
        outer_radius=1.5,
        zodiac_inner_radius=1.2
    )

    # Act
    draw_zodiac_separations_and_glyphs(ax, chart_style)

    # Assert
    assert len(ax.texts) == 12       # Collection des textes

    angles = []

    for index in range(0, 12):
        degree = index * 30 + 15
        angle = math.radians(degree)
        angles.append(angle)

    for text, angle in zip(ax.texts, angles, strict=True):
        position = text.get_position() # (angle_en_radians, rayon)
        assert position == pytest.approx((angle, chart_style.zodiac_radius))
        # approx(expected, rel=None, abs=None, nan_ok=False)
        # (angle, chart_style.zodiac_radius) = expected


# -------------------------------------------------------------------------------------------
def test_draw_zodiac_separations_and_glyphs_style(ax):

    # Arrange
    chart_style = ChartStyle(
        zodiac_line_color="purple",
        zodiac_linewidth=2.5,
        zodiac_glyphs_fontcolor="orange",
        zodiac_glyphs_fontsize=30,
        glyph_bbox_facecolor="yellow",
        glyph_bbox_edgecolor="purple",
        glyph_bbox_pad=0.8
    )


    # Act
    draw_zodiac_separations_and_glyphs(ax, chart_style)

    # Assert
    assert len(ax.texts) == 12
    assert len(ax.lines) == 12

    for text in ax.texts:
        assert text.get_color() == chart_style.zodiac_glyphs_fontcolor
        assert text.get_fontsize() == chart_style.zodiac_glyphs_fontsize

        bbox = text.get_bbox_patch()
        assert bbox is not None
        assert bbox.get_facecolor() == pytest.approx(to_rgba(chart_style.glyph_bbox_facecolor))
        assert bbox.get_edgecolor() == pytest.approx(to_rgba(chart_style.glyph_bbox_edgecolor))

        pad = bbox.get_boxstyle().pad
        assert pad == round(chart_style.glyph_bbox_pad / chart_style.zodiac_glyphs_fontsize, 2)
        # Matplotlib normalise le pad par rapport à la taille de police,
        # puis le formate avec deux décimales dans Text.set_bbox().

    for line in ax.lines:
        assert line.get_color() == chart_style.zodiac_line_color
        assert line.get_linewidth() == chart_style.zodiac_linewidth


# ------------------------- bbox = text.get_bbox_patch() --------------------------------------------
# Elle retourne un objet de type FancyBboxPatch, qui représente l'encadré.

# Tu peux ensuite utiliser les méthodes suivantes :
# Couleur de fond	    bbox.get_facecolor()
# Couleur de bordure	bbox.get_edgecolor()
# Marge intérieure	    bbox.get_boxstyle().pad

# Construisons maintenant nos assertions
# Dans ta boucle sur les textes, tu dois vérifier quatre choses :

# Existence du bbox	        Différent de None
# Couleur de fond	        Conversion RGBA de glyph_bbox_facecolor
# Couleur de bordure	    Conversion RGBA de glyph_bbox_edgecolor
# Marge	                    Marge normalisée et arrondie
# expected_pad = round(chart_style.glyph_bbox_pad / chart_style.zodiac_glyphs_fontsize, 2)
# ----------------------------------------------------------------------------------------------------