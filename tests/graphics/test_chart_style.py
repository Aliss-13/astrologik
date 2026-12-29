import math
import pytest

from dataclasses import FrozenInstanceError
from types import MappingProxyType

from graphics.style import (
    ChartStyle,
    get_default_planets_colors,
    get_default_aspects_colors
)

# python -m pytest tests/graphics/test_chart_style.py -v

# --------------------------------------------------------------------------------------------------------------------
def test_chart_style_default_initialization():
    style = ChartStyle()

    planets_colors_copy = get_default_planets_colors()
    aspects_colors_copy = get_default_aspects_colors()

    assert isinstance(style, ChartStyle) # style est bien une instance de ChartStyle.
    assert style.planets_colors == planets_colors_copy # Les deux palettes correspondent aux palettes par défaut.
    assert style.aspects_colors == aspects_colors_copy
    assert isinstance(style.planets_colors, MappingProxyType) # Les deux palettes sont des instances de MappingProxyType.
    assert isinstance(style.aspects_colors, MappingProxyType)

# --------------------------------------------------------------------------------------------------------------------
def test_chart_style_custom_initialization():

    custom_style = ChartStyle(
        outer_radius_color="purple",
        planet_fontsize=20,
        aspect_linewidth=0,
        figure_size=(8, 12),
    )

    assert custom_style.outer_radius_color == "purple"
    assert custom_style.planet_fontsize == 20
    assert custom_style.aspect_linewidth == 0
    assert custom_style.figure_size == (8, 12)

# --------------------------------------------------------------------------------------------------------------------
def test_chart_style_partial_palettes():

    custom_style = ChartStyle(
    planets_colors={"Soleil": "hotpink"},
    aspects_colors={"Trigone": "orange"}
    )

    assert custom_style.planets_colors["Soleil"] == "hotpink"
    assert custom_style.planets_colors["Lune"] == get_default_planets_colors()["Lune"]

    assert custom_style.aspects_colors["Trigone"] == "orange"
    assert custom_style.aspects_colors["Opposition"] == get_default_aspects_colors()["Opposition"]

    assert len(custom_style.planets_colors) == 10
    assert len(custom_style.aspects_colors) == 5

# --------------------------------------------------------------------------------------------------------------------
def test_chart_style_empty_palettes():

    custom_style = ChartStyle(
    planets_colors={},
    aspects_colors={}
    )

    assert custom_style.planets_colors == get_default_planets_colors()
    assert custom_style.aspects_colors == get_default_aspects_colors()

# --------------------------------------------------------------------------------------------------------------------
def test_chart_style_frozen_attributes():
    style = ChartStyle()

    with pytest.raises(FrozenInstanceError):
        style.outer_radius = 2.0


# def test_chart_style_frozen_palettes():
    # style = ChartStyle()

    # with pytest.raises(TypeError):
        # style.planets_colors["Soleil"] = "pink"

    # with pytest.raises(TypeError):
        # style.aspects_colors["Trigone"] = "orange"

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "palette_name, key, color",
    [("planets_colors", "Soleil", "pink"), ("aspects_colors", "Trigone", "orange")]
    )

def test_chart_style_frozen_palettes(palette_name, key, color):
    style = ChartStyle()

    with pytest.raises(TypeError):
        getattr(style, palette_name)[key] = color
        # style.planets_colors est équivalent à getattr(style, "planets_colors")

# --------------------------------------------------------------------------------------------------------------------
def test_chart_style_independent_palettes():

    original_planets_colors = {"Soleil": "pink"}
    original_aspects_colors = {"Trigone": "orange"}

    style = ChartStyle(
        planets_colors=original_planets_colors,
        aspects_colors=original_aspects_colors
    )

    original_planets_colors["Soleil"] = "blue"
    original_aspects_colors["Trigone"] = "green"

    assert style.planets_colors["Soleil"] == "pink"
    assert style.aspects_colors["Trigone"] == "orange"

    assert original_planets_colors["Soleil"] == "blue"
    assert original_aspects_colors["Trigone"] == "green"

# --------------------------------------------------------------------------------------------------------------------
def test_chart_style_independent_glyph_bbox():
    style = ChartStyle()

    first_bbox = style.glyph_bbox
    second_bbox = style.glyph_bbox

    assert first_bbox == second_bbox        # Les deux dictionnaires ont initialement le même contenu.
    assert first_bbox is not second_bbox    # Les deux dictionnaires sont deux objets distincts en mémoire.

    first_bbox["facecolor"] = ["green"]

    assert second_bbox["facecolor"] == "white"         # Modifier first_bbox ne modifie pas second_bbox.
    assert style.glyph_bbox["facecolor"] == "white"    # Modifier first_bbox ne modifie pas la configuration de style.

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "radius_name",
    ["outer_radius", "zodiac_inner_radius", "graduation_inner_radius", "houses_inner_radius",
     "planet_radius", "central_radius"]
)

@pytest.mark.parametrize("value", [math.inf, -math.inf, math.nan])

    # --------------------------------------------- Paramétrisations cumulées --------------------------------------------------------
    # Plutôt que d'écrire manuellement les 18 combinaisons, pytest permet de superposer deux décorateurs @pytest.mark.parametrize.

    # Par exemple :
    # @pytest.mark.parametrize("letter", ["A", "B"])
    # @pytest.mark.parametrize("number", [1, 2, 3])
    # def test_example(letter, number):
    # print(letter, number)

    # Pytest générera automatiquement toutes les combinaisons.
    # C'est ce qu'on appelle un produit cartésien.
    # --------------------------------------------------------------------------------------------------------------------------------

def test_chart_style_non_finite_radii(radius_name, value):

    # ------------------------------------- Déballage de dictionnaire avec ** -------------------------------------
    # Habituellement, nous écrivons :
    # style = ChartStyle(outer_radius=math.inf)

    # Mais ici, le nom de l'attribut est contenu dans une variable. Nous ne pouvons donc pas écrire :
    # style = ChartStyle(radius_name=value)
    # Python chercherait un paramètre littéralement nommé radius_name.
    # Et, naturellement, il nous enverrait promener avec un TypeError.
    # La solution consiste à construire un dictionnaire, puis à utiliser l'opérateur **.

    # Un petit exemple indépendant
    # def presentation(name, age):
    #   print(name, age)
    #   parameters = {"name": "Aliss", "age": 39}
    #   presentation(**parameters)
    # Python déballe le dictionnaire pour transmettre son contenu sous forme d'arguments nommés.
    # L'appel est donc équivalent à :
    # presentation(name="Aliss", age=39)
    # -----------------------------------------------------------------------------------------------------------------

    # Construire le dictionnaire de paramètres
    parameters = {radius_name: value} # La clé d'un dictionnaire peut elle-même être une variable.

    # Vérifier que la construction de ChartStyle lève bien le ValueError attendu
    with pytest.raises(ValueError, match="Tous les rayons doivent être des nombres finis."):
        ChartStyle(**parameters)

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
"radius_name, value",
[
    ("outer_radius", 0.75),  # Égalité
    ("outer_radius", 0.74),  # Inversion

    ("zodiac_inner_radius", 0.70),  # Égalité
    ("zodiac_inner_radius", 0.69),  # Inversion

    ("graduation_inner_radius", 0.60),  # Égalité
    ("graduation_inner_radius", 0.59),  # Inversion

    ("houses_inner_radius", 0.44),  # Égalité
    ("houses_inner_radius", 0.43),  # Inversion

    ("planet_radius", 0.25),  # Égalité
    ("planet_radius", 0.24),  # Inversion

    ("central_radius", 0),
    ("central_radius", -0.01)
]
)

def test_chart_style_invalid_geometric_coherence(radius_name, value):

    parameters = {radius_name: value}

    with pytest.raises(ValueError, match="La cohérence géométrique du dessin n'est pas respectée : "
                    "les rayons doivent être strictement positifs et décroissants."):
        ChartStyle(**parameters)

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "linewidth",
    ["outer_radius_linewidth", "zodiac_inner_radius_linewidth", "graduation_inner_radius_linewidth", "houses_inner_radius_linewidth",
    "central_radius_linewidth", "zodiac_linewidth", "house_linewidth", "axis_cross_linewidth", "aspect_linewidth",
    "planet_marker_linewidth", "graduation_linewidth", "axis_cross_marker_linewidth"]
)

@pytest.mark.parametrize("value", [math.inf, -math.inf, math.nan, -0.0001])

def test_chart_style_invalid_linewidth_value(linewidth, value):
    parameters = {linewidth: value}

    with pytest.raises(ValueError, match="L'épaisseur des lignes doit être finie, positive ou nulle."):
        ChartStyle(**parameters)

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "linewidth",
    ["outer_radius_linewidth", "zodiac_inner_radius_linewidth", "graduation_inner_radius_linewidth", "houses_inner_radius_linewidth",
    "central_radius_linewidth", "zodiac_linewidth", "house_linewidth", "axis_cross_linewidth", "aspect_linewidth",
    "planet_marker_linewidth", "graduation_linewidth", "axis_cross_marker_linewidth"]
)

@pytest.mark.parametrize("value", [0])

def test_chart_style_zero_linewidth(linewidth, value):

    # Écrire dynamiquement un paramètre à la construction
    parameters = {linewidth: value}
    custom_style = ChartStyle(**parameters)

    # Lire dynamiquement un attribut
    assert getattr(custom_style, linewidth) == value
    # getattr() récupère la valeur de l'attribut dont le nom est contenu dans la variable linewidth.

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "fontsize_name",
    ["planet_fontsize", "zodiac_glyphs_fontsize", "axis_cross_fontsize", "house_number_fontsize"]
)

@pytest.mark.parametrize("value", [0, math.inf, -math.inf, math.nan, -0.0001])

def test_chart_style_invalid_fontsize_value(fontsize_name, value):
    parameters = {fontsize_name: value}

    with pytest.raises(ValueError, match="La taille de la police doit être finie et strictement positive."):
        ChartStyle(**parameters)

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("figure_size", [(10, 10, 10), (1,), ()])

def test_chart_style_invalid_figure_size_length(figure_size):
    with pytest.raises(ValueError, match="La surface de dessin doit avoir une longueur et une largeur."):
        ChartStyle(figure_size=figure_size)
        # Tu transmets ici un argument positionnel.
        # Python va donc affecter ton tuple au premier paramètre du constructeur, qui est planets_colors, et non figure_size.
        # Il faut utiliser un argument nommé
        # Petite astuce de débogage : tu peux consulter la signature du constructeur avec inspect.signature().
        # from inspect import signature
        # print(signature(ChartStyle))
        # Tu verras apparaître tous les paramètres de notre dataclass, dans leur ordre de déclaration, avec leurs valeurs par défaut.

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("value", [0, math.inf, -math.inf, math.nan, -0.0001])
@pytest.mark.parametrize("dimension_index", [0, 1])

def test_chart_style_invalid_figure_size_value(dimension_index, value):

    dimensions = [10, 10]
    dimensions[dimension_index] = value
    figure_size = tuple(dimensions)

    with pytest.raises(ValueError, match="Les dimensions de la surface de dessin doivent être finies et strictement positives."):
        ChartStyle(figure_size=figure_size)

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("axis_cross_marker_size", [math.inf, -math.inf, math.nan, -0.0001])

def test_chart_style_invalid_axis_cross_marker_size(axis_cross_marker_size):
    with pytest.raises(ValueError, match="La taille du repère des Angles doit être finie, positive ou nulle."):
        ChartStyle(axis_cross_marker_size=axis_cross_marker_size)

# --------------------------------------------------------------------------------------------------------------------
def test_chart_style_zero_axis_cross_marker_size():
    custom_style = ChartStyle(axis_cross_marker_size=0)
    assert custom_style.axis_cross_marker_size == 0

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("value", [math.inf, -math.inf, math.nan, -0.0001])

def test_chart_style_invalid_glyph_bbox_pad(value):
    with pytest.raises(ValueError, match="La marge intérieure de l'arrière-plan des symboles doit être finie, positive ou nulle."):
        ChartStyle(glyph_bbox_pad=value)

# --------------------------------------------------------------------------------------------------------------------
def test_chart_style_zero_glyph_bbox_pad():
    custom_style = ChartStyle(glyph_bbox_pad=0)
    assert custom_style.glyph_bbox_pad == 0

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "color_attribute",
        [
            "outer_radius_color",
            "zodiac_inner_radius_color",
            "graduation_inner_radius_color",
            "houses_inner_radius_color",
            "central_radius_color",
            "graduation_color",
            "house_line_color",
            "axis_cross_linecolor",
            "zodiac_line_color",
            "house_number_fontcolor",
            "zodiac_glyphs_fontcolor",
            "axis_cross_fontcolor",
            "axis_cross_marker_facecolor",
            "axis_cross_marker_edgecolor",
            "glyph_bbox_facecolor",
            "glyph_bbox_edgecolor"
        ]
    )

@pytest.mark.parametrize("value", ["", "licorne", "#GG0000"])    # "#GG0000": Code hexadécimal invalide

def test_chart_style_invalid_single_color(color_attribute, value):
    parameters = {color_attribute: value}

    with pytest.raises(ValueError, match=f"La couleur {value!r} doit être un code couleur valide."):
        ChartStyle(**parameters)

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "palette_name, invalid_key, expected_message",
    [
        ("planets_colors", "licorne", f"L'entrée 'licorne' n'est pas une planète valide."),
        ("aspects_colors", "licorne", f"L'entrée 'licorne' n'est pas un aspect valide.")

    ]
)

def test_chart_style_invalid_palette_key(palette_name, invalid_key, expected_message):
    parameters = {palette_name: {invalid_key: "pink"}}
    with pytest.raises(ValueError, match=expected_message):
        ChartStyle(**parameters)

# -------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "palette_name, key",
    [
        ("planets_colors", "Soleil"),
        ("aspects_colors", "Trigone")
    ]
)
@pytest.mark.parametrize("invalid_color", ["", "licorne", "#GG0000"])

def test_chart_style_invalid_palette_color(palette_name, key, invalid_color):
    parameters = {palette_name: {key: invalid_color}}
    with pytest.raises(ValueError, match=f"La couleur {invalid_color!r} de {key} doit être un code couleur valide."):
        ChartStyle(**parameters)

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "outer_radius, zodiac_inner_radius, expected_radius",
    [
        (1.0, 0.75, 0.875),
        (1.0, 0.80, 0.90),
        (2.0, 1.50, 1.75)

    ]
)

def test_chart_style_zodiac_radius(
    outer_radius, zodiac_inner_radius, expected_radius
):
    custom_style = ChartStyle(outer_radius=outer_radius, zodiac_inner_radius=zodiac_inner_radius)

    assert custom_style.zodiac_radius == pytest.approx(expected_radius)

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "houses_inner_radius, graduation_inner_radius, expected_radius",
    [
        (0.60, 0.70, 0.65),
        (0.55, 0.65, 0.60),
        (0.50, 0.72, 0.61)

    ]
)

def test_chart_style_houses_numbers_radius(
    houses_inner_radius, graduation_inner_radius, expected_radius
):
    custom_style = ChartStyle(houses_inner_radius=houses_inner_radius, graduation_inner_radius=graduation_inner_radius)

    assert custom_style.houses_numbers_radius == pytest.approx(expected_radius)

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "outer_radius, expected_radius",
    [
        (1.0, 1.2),
        (1.5, 1.8),
        (2.0, 2.4)
    ]
)

def test_chart_style_axis_cross_label_radius(
    outer_radius, expected_radius
):
    custom_style = ChartStyle(outer_radius=outer_radius)

    assert custom_style.axis_cross_label_radius == pytest.approx(expected_radius)

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "outer_radius, expected_radius",
    [
        (1.0, 1.3),
        (1.5, 1.95),
        (2.0, 2.6)
    ]
)

def test_chart_style_radial_limit(
    outer_radius, expected_radius
):
    custom_style = ChartStyle(outer_radius=outer_radius)

    assert custom_style.radial_limit == pytest.approx(expected_radius)

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "zodiac_inner_radius, graduation_inner_radius, expected_length_30, expected_length_10, expected_length_5, expected_length_1",
    [
        (0.75, 0.7, 0.05, 0.04, 0.03, 0.02),
        (0.8, 0.7, 0.1, 0.08, 0.06, 0.04),
        (0.9, 0.65, 0.25, 0.2, 0.15, 0.1)
    ]
)

def test_chart_style_graduation_length(
    zodiac_inner_radius, graduation_inner_radius, expected_length_30, expected_length_10, expected_length_5, expected_length_1
):
    custom_style = ChartStyle(zodiac_inner_radius=zodiac_inner_radius, graduation_inner_radius=graduation_inner_radius)

    assert custom_style.graduation_length_30 == pytest.approx(expected_length_30)
    assert custom_style.graduation_length_10 == pytest.approx(expected_length_10)
    assert custom_style.graduation_length_5 == pytest.approx(expected_length_5)
    assert custom_style.graduation_length_1 == pytest.approx(expected_length_1)

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "houses_inner_radius, planet_radius, expected_planet_arc_radius, expected_planet_marker_end_radius",
    [
        (0.6, 0.44, 0.52, 0.48),
        (0.65, 0.48, 0.565, 0.5225),
        (0.5, 0.3, 0.4, 0.35)
    ]
)

def test_chart_style_planet_marker_radii(
    houses_inner_radius, planet_radius, expected_planet_arc_radius, expected_planet_marker_end_radius
):
    custom_style = ChartStyle(houses_inner_radius=houses_inner_radius, planet_radius=planet_radius)

    assert custom_style.planet_arc_radius == pytest.approx(expected_planet_arc_radius)
    assert custom_style.planet_marker_end_radius == pytest.approx(expected_planet_marker_end_radius)

# --------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "glyph_bbox_facecolor, glyph_bbox_edgecolor, glyph_bbox_pad, expected",
    [
        ("white", "none", 0.5, {
                                "facecolor": "white",
                                "edgecolor": "none",
                                "pad": 0.5
                            }
        ),
        ("lightyellow", "purple", 1.0, {
                                            "facecolor": "lightyellow",
                                            "edgecolor": "purple",
                                            "pad": 1.0
                                        }
        )
    ]
)

def test_chart_style_glyph_bbox(
    glyph_bbox_facecolor, glyph_bbox_edgecolor, glyph_bbox_pad, expected
):
    custom_style = ChartStyle(glyph_bbox_facecolor=glyph_bbox_facecolor, glyph_bbox_edgecolor=glyph_bbox_edgecolor, glyph_bbox_pad=glyph_bbox_pad)

    assert custom_style.glyph_bbox == expected