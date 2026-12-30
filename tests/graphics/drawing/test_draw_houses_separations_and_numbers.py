import math
import pytest

from graphics.drawing import draw_houses_separations_and_numbers
from graphics.style import ChartStyle

# python -m pytest tests/graphics/drawing/test_draw_houses_separations_and_numbers.py -v


@pytest.fixture
def houses_longitudes_for_test():

    houses_longitudes = (
        0.0, 20.0, 50.0, 90.0,
        110.0, 140.0, 180.0, 200.0,
        230.0, 270.0, 290.0, 320.0
    )

    return houses_longitudes

# -------------------------------------------------------------------------------------------
def test_draw_houses_separations_and_numbers_creates_expected_artists(ax, houses_longitudes_for_test):

    # Arrange
    chart_style = ChartStyle()

    # Act
    draw_houses_separations_and_numbers(ax, houses_longitudes_for_test, chart_style)

    # Assert
    assert len(ax.lines) == 12
    assert len(ax.texts) == 12
    assert len(ax.collections) == 0

# -------------------------------------------------------------------------------------------
def test_draw_houses_separations_and_numbers_line_coordinates(ax, houses_longitudes_for_test):

    # Arrange
    chart_style = ChartStyle(
        outer_radius=1.5,
        zodiac_inner_radius=1.2,
        graduation_inner_radius=1.1,
        central_radius=0.3
    )

    longitudes_rad = []

    for longitude in houses_longitudes_for_test:
        longitude_rad = math.radians(longitude)
        longitudes_rad.append(longitude_rad)

    # Act
    draw_houses_separations_and_numbers(ax, houses_longitudes_for_test, chart_style)

    # Assert
    assert len(ax.lines) == 12       # Collection des lignes

    for line, longitude_rad in zip(ax.lines, longitudes_rad, strict=True):
        assert line.get_xdata() == pytest.approx([longitude_rad, longitude_rad])
        assert line.get_ydata() == pytest.approx([
            chart_style.central_radius,
            chart_style.graduation_inner_radius
        ])

# -------------------------------------------------------------------------------------------
def test_draw_houses_separations_and_numbers_numbers_order(ax, houses_longitudes_for_test):

    # Arrange
    chart_style = ChartStyle()

    expected_numbers = [
        "I", "II", "III", "IV", "V", "VI",
        "VII", "VIII", "IX", "X", "XI", "XII"]

    # Act
    draw_houses_separations_and_numbers(ax, houses_longitudes_for_test, chart_style)

    # Assert
    assert len(ax.texts) == 12       # Collection des textes

    labels = []

    for text in ax.texts:
        label = text.get_text()
        labels.append(label)

    assert labels == expected_numbers

# -------------------------------------------------------------------------------------------
def test_draw_houses_separations_and_numbers_numbers_positions(ax, houses_longitudes_for_test):

    # Arrange
    chart_style = ChartStyle(
        outer_radius=1.5,
        zodiac_inner_radius=1.1,
        graduation_inner_radius=0.9,
        houses_inner_radius=0.7,
        planet_radius=0.4,
        central_radius=0.2
    )

    centers = [10, 35, 70, 100, 125, 160, 190, 215, 250, 280, 305, 340]

    centers_rad = []

    for center in centers:
        center_rad = math.radians(center)
        centers_rad.append(center_rad)

    # Act
    draw_houses_separations_and_numbers(ax, houses_longitudes_for_test, chart_style)

    # Assert
    assert len(ax.texts) == 12       # Collection des textes

    for text, center_rad in zip(ax.texts, centers_rad, strict=True):
        position = text.get_position() # (angle_en_radians, rayon)
        assert position == pytest.approx((center_rad, chart_style.houses_numbers_radius))

# -------------------------------------------------------------------------------------------
def test_draw_houses_separations_and_numbers_wrap_around_zero(ax):

    # Arrange
    chart_style = ChartStyle()

    houses_longitudes = (
        350.0, 20.0, 50.0, 80.0,
        110.0, 140.0, 170.0, 200.0,
        230.0, 260.0, 290.0, 320.0
    )

    centers = [5, 35, 65, 95, 125, 155, 185, 215, 245, 275, 305, 335]

    centers_rad = []

    for center in centers:
        center_rad = math.radians(center)
        centers_rad.append(center_rad)

    # Act
    draw_houses_separations_and_numbers(ax, houses_longitudes, chart_style)

    # Assert
    assert len(ax.texts) == 12       # Collection des textes

    for text, center_rad in zip(ax.texts, centers_rad, strict=True):
        position = text.get_position() # (angle_en_radians, rayon)
        assert position == pytest.approx((center_rad, chart_style.houses_numbers_radius))

# -------------------------------------------------------------------------------------------
def test_draw_houses_separations_and_numbers_custom_style(ax, houses_longitudes_for_test):

    # Arrange
    chart_style = ChartStyle(
        house_line_color="purple",
        house_linewidth=2.5,
        house_number_fontcolor="orange",
        house_number_fontsize=20,
        house_number_fontfamily="monospace"
    )

    # Act
    draw_houses_separations_and_numbers(ax, houses_longitudes_for_test, chart_style)

    # Assert
    assert len(ax.lines) == 12
    assert len(ax.texts) == 12

    for line in ax.lines:
        assert line.get_color() == chart_style.house_line_color
        assert line.get_linewidth() == chart_style.house_linewidth


    for text in ax.texts:
        assert text.get_color() == chart_style.house_number_fontcolor
        assert text.get_fontsize() == chart_style.house_number_fontsize
        assert text.get_fontfamily() == [chart_style.house_number_fontfamily]
        assert text.get_horizontalalignment() == "center"
        assert text.get_verticalalignment() == "center"

#-------------------------------------------------------------------------------------------------------------------------
def test_draw_houses_separations_and_numbers_undefined_houses(ax):

    # Arrange
    chart_style = ChartStyle()

    houses_longitudes = None

    # Act
    draw_houses_separations_and_numbers(ax, houses_longitudes, chart_style)

    # Assert
    assert len(ax.lines) == 0
    assert len(ax.texts) == 0
    assert len(ax.collections) == 0