import math
import pytest
import numpy as np
from matplotlib.colors import to_rgba

from matplotlib.markers import MarkerStyle
# Matplotlib possède une classe qui permet de construire la géométrie attendue d'un marqueur : MarkerStyle.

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


#---------------------------------------------------------------------------------------------------------------------------
def test_draw_chart_angles_axis_cross_marker_style(ax):

    # Dernière partie : le style des marqueurs
    # Nous allons retrouver nos objets PathCollection, créés par ax.scatter().

    # Cette fois, nous avons cinq propriétés à vérifier :
    # get_facecolors()	    Couleurs de remplissage
    # get_edgecolors()	    Couleurs des contours
    # get_sizes()	        Tailles des marqueurs
    # get_linewidths()	    Épaisseurs des contours
    # get_paths()	        Chemins géométriques définissant les formes

    # Remarque que les noms de ces méthodes sont au pluriel, contrairement aux méthodes de Line2D.

    # Méthode	            Valeur	                            Type
    # get_facecolors()	    [[1. 1. 1. 1.]]	                    numpy.ndarray           white : format RGBA : (1, 1, 1, 1)
    # get_edgecolors()	    [[0.50196078 0. 0.50196078 1.]]	    numpy.ndarray           purple : format RGBA : (0.502, 0, 0.502, 1)
    # get_sizes()	        [50]	                            numpy.ndarray
    # get_linewidths()	    [2.5]	                            list ou numpy.ndarray selon la version
    # Le terme ndarray signifie N-dimensional array, autrement dit « tableau à N dimensions ».
    # C'est un type d'objet capable de représenter des tableaux de différentes dimensions.

    # [1., 1., 1., 1.]     # Tableau 1D
    # [[1., 1., 1., 1.]]   # Tableau 2D

    # type(array)	Type de l'objet
    # array.dtype	Type des éléments contenus
    # array.ndim	Nombre de dimensions
    # array.shape	Taille de chaque dimension
    # array.size	Nombre total d'éléments

    # colors = np.array([[1., 0., 0., 1.], [0., 0., 1., 1.]])
    # print(colors.shape)  (2, 4)
    # print(colors.ndim) 2
    # print(colors.size) 8
    # print(len(colors)) 2
    # print(colors[0]) [1., 0., 0., 1.]
    # print(colors[1]) [0., 0., 1., 1.]
    # print(colors[1][2]) 1.0

    # Pour convertir les couleurs de chaînes de caractère => RGBA
    # from matplotlib.colors import to_rgba
    # Cette fonction accepte notamment les noms de couleurs et les codes hexadécimaux.


    # Arrange
    chart_style = ChartStyle(
        axis_cross_marker_facecolor="yellow",
        axis_cross_marker_edgecolor="purple",
        axis_cross_marker_size=50,
        axis_cross_marker_linewidth=2.5
        )

    chart_angles = {"MC": math.pi / 2}

    # Act
    draw_chart_angles_axis_cross(ax, chart_angles, chart_style)

    # Récupération de la PathCollection
    assert len(ax.collections) == 1
    collection = ax.collections[0]

    actual_facecolor = collection.get_facecolors()[0]
    expected_facecolor = to_rgba(chart_style.axis_cross_marker_facecolor)

    actual_edgecolor = collection.get_edgecolors()[0]
    expected_edgecolor = to_rgba(chart_style.axis_cross_marker_edgecolor)

    size = collection.get_sizes()[0]
    linewidth = collection.get_linewidths()[0]

    assert tuple(actual_facecolor) == pytest.approx(expected_facecolor)
    # to_rgba("purple")	                Convertir un nom de couleur en RGBA
    # tuple(actual_color)	            Convertir le tableau NumPy en tuple
    # pytest.approx(expected_color)	    Permettre une comparaison numérique approchée

    assert tuple(actual_edgecolor) == pytest.approx(expected_edgecolor)
    assert size == chart_style.axis_cross_marker_size
    assert linewidth == chart_style.axis_cross_marker_linewidth

#---------------------------------------------------------------------------------------------------------------------------
def test_draw_chart_angles_axis_cross_marker_shape(ax):

    # Arrange
    chart_style = ChartStyle(axis_cross_marker_shape="s")

    chart_angles = {"MC": math.pi / 2}

    # Act
    draw_chart_angles_axis_cross(ax, chart_angles, chart_style)

    # Récupération de la PathCollection
    assert len(ax.collections) == 1
    collection = ax.collections[0]

    paths = collection.get_paths()
    assert len(paths) == 1

    actual_path = paths[0]

    # Application de la translation
    marker_style = MarkerStyle(chart_style.axis_cross_marker_shape)
    path = marker_style.get_path()

    expected_path = path.transformed(marker_style.get_transform())

    # Comparaison des coordonnées des points et des codes de déplacement
    assert actual_path.vertices == pytest.approx(expected_path.vertices)
    assert np.array_equal(actual_path.codes, expected_path.codes)

#---------------------------------------------------------------------------------------------------------------------------
def test_draw_chart_angles_axis_cross_partial_angles(ax):

    chart_style = ChartStyle()

    chart_angles = {
        "MC": math.pi / 2,
        "IC": 3 * math.pi / 2
    }

    # Act
    draw_chart_angles_axis_cross(ax, chart_angles, chart_style)

    # Assert
    assert len(ax.lines) == 2
    assert len(ax.texts) == 2
    assert len(ax.collections) == 2

    labels = set()

    for text in ax.texts:
        label = text.get_text()
        labels.add(label)

    expected_labels = set(chart_angles.keys())

    assert labels == expected_labels

    # Type	    Ordonné	    Doublons	Modifiable	    Indexable
    # list	    Oui	        Oui	        Oui	            Oui
    # tuple	    Oui	        Oui	        Non	            Oui
    # set	    Non	        Non	        Oui	            Non

#---------------------------------------------------------------------------------------------------------------------------
def test_draw_chart_angles_axis_cross_empty_angles(ax):

    chart_style = ChartStyle()

    chart_angles = {}

    # Act
    draw_chart_angles_axis_cross(ax, chart_angles, chart_style)

    # Assert
    assert len(ax.lines) == 0
    assert len(ax.texts) == 0
    assert len(ax.collections) == 0