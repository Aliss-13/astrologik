import math
import pytest

from graphics.style import ChartStyle
from graphics.drawing import draw_chart_angles_axis_cross


# python -m pytest tests/graphics/drawing/test_draw_chart_angles_axis_cross.py -v

def test_draw_chart_angles_axis_cross_creates_expected_artists(ax):

    # Arrange
    chart_style = ChartStyle()

    chart_angles = {
        "ASC": math.pi,
        "DESC": 0,
        "MC": math.pi / 2,
        "IC": 3 * math.pi / 2
    }

    # Act
    draw_chart_angles_axis_cross(ax, chart_angles, chart_style)

    # Assert
    assert len(ax.lines) == 4       # Collection des lignes
    assert len(ax.texts) == 4       # Collection des textes
    assert len(ax.collections) == 4 # Collection contenant notamment les nuages de points

    # Méthode de création	    Type d'objet créé	        Attribut de stockage
    # ax.plot()	                Line2D	                    ax.lines
    # ax.text()	                Text	                    ax.texts
    # ax.scatter()	            PathCollection	            ax.collections

    # Petite subtilité à retenir : si tu dessines trois points avec un seul appel à scatter() :
    # ax.scatter([0, 1, 2], [0.3, 0.4, 0.5])
    # Tu obtiens une seule PathCollection contenant trois points, et non trois PathCollection.
    # C'est le nombre d'objets graphiques que nous vérifions actuellement. Nous vérifierons leur contenu dans les prochains tests.

#---------------------------------------------------------------------------------------------------------------------------
def test_draw_chart_angles_axis_cross_label_positions(ax):

    # get_text()	    Le contenu du texte (str)
    # get_position()	Les coordonnées du texte (tuple : angle_en_radians, rayon)

    # Arrange
    chart_style = ChartStyle(outer_radius=1.5)

    chart_angles = {
        "ASC": math.pi,
        "DESC": 0,
        "MC": math.pi / 2,
        "IC": 3 * math.pi / 2
    }

    # Act
    draw_chart_angles_axis_cross(ax, chart_angles, chart_style)

    # Assert

    positions = {}

    for text in ax.texts:
        label = text.get_text()
        position = text.get_position()

        positions[label] = position

    assert len(ax.texts) == 4
    assert positions.keys() == chart_angles.keys()

    for key, value in positions.items():
        assert value == pytest.approx((chart_angles[key], chart_style.axis_cross_label_radius))


#---------------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "label, angle",
    [
        ("ASC", math.pi),
        ("DESC", 0),
        ("MC", math.pi / 2),
        ("IC", 3 * math.pi / 2)
    ]
)

def test_draw_chart_angles_axis_cross_radial_segment(ax, label, angle):

    # line.get_xdata()	Tableau NumPy des angles
    # line.get_ydata()	Tableau NumPy des rayons

    # Arrange
    chart_style = ChartStyle(
        central_radius=0.3,
        outer_radius=1.5
    )

    chart_angles = {label: angle}

    # Act
    draw_chart_angles_axis_cross(ax, chart_angles, chart_style)

    # Assert : vérifier le nombre de lignes
    assert len(ax.lines) == 1

    # Récupérer l'objet Line2D
    line = ax.lines[0]

    # Vérifier les coordonnées angulaires
    assert line.get_xdata() == pytest.approx([angle, angle])

    # Vérifier les coordonnées radiales
    assert line.get_ydata() == pytest.approx([chart_style.central_radius, chart_style.outer_radius])


#---------------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "label, angle",
    [
        ("ASC", math.pi),
        ("DESC", 0),
        ("MC", math.pi / 2),
        ("IC", 3 * math.pi / 2)
    ]
)
def test_draw_chart_angles_axis_cross_marker_position(ax, label, angle):

    # La méthode get_offsets() permet de récupérer les coordonnées des points créés par scatter().

    # Arrange
    chart_style = ChartStyle(outer_radius=1.5)
    chart_angles = {label: angle}

    # Act
    draw_chart_angles_axis_cross(ax, chart_angles, chart_style)

    # Assert : vérifier le nombre de collections
    assert len(ax.collections) == 1

    # Récupérer la collection
    collection = ax.collections[0]

    # Récupérer les coordonnées
    offsets = collection.get_offsets()

    # Vérifier les dimensions du tableau
    assert offsets.shape == (1, 2)

    # Vérifier les coordonnées du marqueur
    assert tuple(offsets[0]) == pytest.approx([angle, chart_style.outer_radius])
    # offsets[0] => [True True]  # Tableau NumPy de booléens
    # la conversion en tuple permet de comparer les coordonnées numériques plutôt que le tableau numpy
    assert offsets[0][0] == pytest.approx(angle)
    assert offsets[0][1] == pytest.approx(chart_style.outer_radius)


#---------------------------------------------------------------------------------------------------------------------------
def test_draw_chart_angles_axis_cross_line_style(ax):

    # Objet graphique	        Propriétés à vérifier
    # Line2D	                Couleur, épaisseur
    # Text	                    Couleur, taille, famille, style et graisse de police
    # PathCollection	        Couleurs, taille, épaisseur et forme du marqueur

    # Méthode	                Information récupérée
    # get_color()	            Couleur de la ligne
    # get_linewidth()	        Épaisseur de la ligne

    # Arrange
    chart_style = ChartStyle(
        axis_cross_linecolor="purple",
        axis_cross_linewidth=2.5
        )

    chart_angles = {"MC": math.pi / 2}

    # Act
    draw_chart_angles_axis_cross(ax, chart_angles, chart_style)

    # Assert
    assert len(ax.lines) == 1

    # Récupérer l'objet Line2D
    line = ax.lines[0]

    assert line.get_color() == chart_style.axis_cross_linecolor
    assert line.get_linewidth() == chart_style.axis_cross_linewidth


#---------------------------------------------------------------------------------------------------------------------------
def test_draw_chart_angles_axis_cross_text_style(ax):

    # Nous connaissons déjà get_text() et get_position().
    # Découvrons maintenant les méthodes permettant de récupérer les propriétés typographiques.
    # get_color()	        Couleur du texte
    # get_fontsize()	    Taille de la police
    # get_fontfamily()	    Famille de police
    # get_fontstyle()	    Style de police
    # get_fontweight()	    Graisse de police

    # Méthode	            Valeur	            Type
    # get_color()	        "purple"	        str
    # get_fontsize()	    20.0	            float
    # get_fontfamily()	    ["serif"]	        list
    # get_fontstyle()	    "italic"	        str
    # get_fontweight()	    "bold"	            str

    # Arrange
    chart_style = ChartStyle(
        axis_cross_fontcolor="purple",
        axis_cross_fontsize=20,
        axis_cross_fontfamily="monospace",
        axis_cross_fontstyle="normal",
        axis_cross_fontweight="light"
        )

    chart_angles = {"MC": math.pi / 2}

    # Act
    draw_chart_angles_axis_cross(ax, chart_angles, chart_style)

    # Assert
    assert len(ax.texts) == 1

    text = ax.texts[0]

    assert text.get_color() == chart_style.axis_cross_fontcolor
    assert text.get_fontsize() == chart_style.axis_cross_fontsize
    assert text.get_fontfamily() == [chart_style.axis_cross_fontfamily]
    assert text.get_fontstyle() == chart_style.axis_cross_fontstyle
    assert text.get_fontweight() == chart_style.axis_cross_fontweight


# Dernière partie : le style des marqueurs
# Nous allons retrouver nos objets PathCollection, créés par ax.scatter().

# Cette fois, nous avons cinq propriétés à vérifier :
# get_facecolors()	    Couleurs de remplissage
# get_edgecolors()	    Couleurs des contours
# get_sizes()	        Tailles des marqueurs
# get_linewidths()	    Épaisseurs des contours
# get_paths()	        Chemins géométriques définissant les formes

# Remarque que les noms de ces méthodes sont au pluriel, contrairement aux méthodes de Line2D.
