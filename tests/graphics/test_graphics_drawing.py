import matplotlib

matplotlib.use("Agg")

# Backend Agg ----------------------------------- Exécuter Matplotlib sans interface graphique
# Dans Matplotlib, le backend est la partie chargée notamment de transformer nos objets graphiques en un rendu exploitable.
#
# Notre code Python         Figure, Axes, lignes, textes...
# Backend interactif        TkAgg, QtAgg...                     Fenêtre graphique et interactions utilisateur
# Backend Agg               Non interactif                      Rendu en mémoire et export d'images matricielles

# Pour nos tests automatisés, nous n'avons pas besoin de fenêtre graphique.
# Nous allons donc sélectionner explicitement le backend Agg.

# Il est préférable de sélectionner le backend avant d'importer pyplot et avant de créer des figures.
# Plus tard, nous pourrons centraliser cette configuration pour l'ensemble de nos tests graphiques.

import matplotlib.pyplot as plt
import math
import pytest
import numpy as np

from graphics.style import ChartStyle
from graphics.drawing import configure_axes, draw_chart_angles_axis_cross

# Avant de commencer nos assertions, nous allons étudier cinq concepts.

# Backend Agg	                    Exécuter Matplotlib sans interface graphique
# Artist	                        Comprendre les objets qui composent un dessin
# Méthodes get_*()	                Récupérer les propriétés des objets graphiques
# Fixture avec yield	            Préparer et nettoyer notre environnement de test
# Comparaison des couleurs RGBA	    Vérifier les couleurs indépendamment de leur représentation


# Artist ----------------------------------- Comprendre les objets qui composent un dessin
# Une ArtistList n'est pas exactement une liste Python classique, mais nous pouvons notamment :
# - connaître sa longueur avec len() ;
# - accéder à un élément par son indice ;
# - parcourir ses éléments avec une boucle for.

# À retenir : dans notre projection polaire, chaque couple de coordonnées correspond à (θ, r), avec l'angle exprimé en radians.

# ax.plot([0, 1], [0.5, 0.5])
# <Axes.ArtistList of 1 lines>
# 1 objet Line2D reliant les points (0, 0.5) et (1, 0.5)

# Expression	    Nature	        Rôle
# ax.plot	        Méthode	        Dessiner des lignes
# ax.lines	        ArtistList	    Contenir les lignes dessinées
# ax.lines[0]	    Line2D	        Représenter la première ligne

# ax.text(0, 0.8, "♏")
# <Axes.ArtistList of 1 texts>
# 1 objet Text placé aux coordonnées (0, 0.8)

# ax.scatter([0, 1, 2], [0.3, 0.4, 0.5])
# <Axes.ArtistList of 1 collections>
# 1 objet PathCollection regroupant 3 points :
# (0, 0.3), (1, 0.4), (2, 0.5)


# Préparation : fig, ax = plt.subplots(...)
# Exécution du test : La fixture fournit ax au test.test_zodiacal_separation(ax)
# Nettoyage : plt.close(fig)


@pytest.fixture
def ax():
    fig, ax = plt.subplots(subplot_kw={"projection": "polar"})  # 1. Création de fig et ax.
    yield ax                                                    # 2. yield ax fournit les axes et suspend la fixture.
                                                                # 3. Pytest exécute notre fonction de test.
                                                                # 4. La fixture reprend son exécution.
    plt.close(fig)                                              # 5. plt.close(fig) ferme la figure, même si une assertion du test a échoué.

# La présence du paramètre ax indique à Pytest que ton test a besoin de la fixture du même nom.
# Ce mécanisme s'appelle l'injection de dépendances (dependency injection).
# Et désormais, chaque fois que tu écriras une nouvelle fonction de test avec le paramètre ax,
# tu disposeras automatiquement d'axes polaires neufs.

# ------------------------------------------ yield
# Nous voilà donc confrontés à un petit problème.
# - Avant le return ax : nous fermerions la figure prématurément.
# - Après le return ax : l'instruction ne serait jamais exécutée.

# Dans une fixture Pytest, yield permet de fournir une valeur au test, puis de reprendre l'exécution de la fixture lorsque le test est terminé.

# Avec return
# def ax():
#   fig, ax = ...
#   return ax
#   plt.close(fig)
# Nettoyage inaccessible.

# Avec yield
# def ax():
#   fig, ax = ...
#   yield ax
#   plt.close(fig)
# Nettoyage après le test.

# Cycle de vie d'une fixture utilisant yield
# 1. Création de fig et ax.
# 2. yield ax fournit les axes et suspend la fixture.
# 3. Pytest exécute notre fonction de test.
# 4. La fixture reprend son exécution.
# 5. plt.close(fig) ferme la figure, même si une assertion du test a échoué.

# return	                                yield
# Fournit une valeur	                    Fournit une valeur
# Termine la fonction	                    Suspend son exécution
# Ne permet pas de reprendre la fonction	Permet de reprendre son exécution
# Adapté aux fixtures simples	            Particulièrement adapté aux fixtures nécessitant un nettoyage

# Par défaut, Pytest utilise une portée function pour les fixtures. Chaque test demandant ax bénéficiera donc de sa propre figure.

# ax.grid(True)   8 lignes angulaires visibles.
# ax.grid(False)  8 lignes angulaires invisibles.

# ax.grid(False)

# Quadrillage angulaire : ax.get_xgridlines()
# assert len(ax.get_xgridlines()) == 8
# for line in ax.get_xgridlines():
#   assert not line.get_visible()

# Expressions génératrices équivalentes
# assert all(not line.get_visible() for line in ax.get_xgridlines())
# assert not any(line.get_visible() for line in ax.get_xgridlines())

# all(expression for element in iterable)
# - expression : quelle expression vérifie qu'une ligne est invisible ?
# - element : quel nom avons-nous donné à chaque ligne ?
# - iterable : quelle méthode renvoie notre collection de lignes ?

# Quadrillage radial : ax.get_ygridlines()
# assert len(ax.get_ygridlines()) > 0
# for line in ax.get_ygridlines():
#   assert not line.get_visible()
# assert all(not line.get_visible() for line in ax.get_ygridlines())



# python -m pytest tests/graphics/test_graphics_drawing.py -v
#---------------------------------------------------------------------------------------------------------------------------
def test_configure_axes_disables_grid(ax):

    # Arrange
    chart_style = ChartStyle()
    theta_offset = 90
    ax.grid(True) # Activer explicitement le quadrillage avec ax.grid(True).

    # Act
    configure_axes(ax, theta_offset, chart_style) # Appeler notre fonction configure_axes() qui renvoie None

    # Réintroduire quelques graduations angulaires et radiales, sans modifier la visibilité du quadrillage.
    ax.set_xticks([0, math.pi/2, math.pi, math.pi * 3/2]) # Quatre graduations angulaires : 0°, 90°, 180° et 270°.
    ax.set_yticks([0.5, 1])                               # Deux graduations radiales : 0.5 et 1.

    # Assert : vérifier que les lignes existent, mais restent invisibles.
    assert len(ax.get_xgridlines()) == 4
    for line in ax.get_xgridlines():
        assert not line.get_visible()

    assert len(ax.get_ygridlines()) == 2
    for line in ax.get_ygridlines():
        assert not line.get_visible()

#---------------------------------------------------------------------------------------------------------------------------
def test_configure_axes_removes_angular_ticks(ax):

    # Pour récupérer les graduations angulaires existantes, Matplotlib fournit la méthode :
    # ax.get_xticks()
    # Elle renvoie un tableau NumPy contenant leurs positions angulaires en radians.

    # Arrange
    chart_style = ChartStyle()
    theta_offset = 90

    # Créer quatre graduations angulaires
    ax.set_xticks([0, math.pi/2, math.pi, 3 * math.pi/2])

    # Vérifier l'existence des 4 graduations angulaires
    assert len(ax.get_xticks()) == 4

    # Act
    configure_axes(ax, theta_offset, chart_style)

    # Assert : vérifier qu'il ne reste aucune graduation
    assert len(ax.get_xticks()) == 0

#---------------------------------------------------------------------------------------------------------------------------
def test_configure_axes_removes_radial_ticks(ax):

    # Arrange
    chart_style = ChartStyle()
    theta_offset = 90

    # Créer 2 graduations radiales
    ax.set_yticks([0.5, 1])

    # Vérifier l'existence des 2 graduations radiales
    assert len(ax.get_yticks()) == 2

    # Act
    configure_axes(ax, theta_offset, chart_style)

    # Assert : vérifier qu'il ne reste aucune graduation
    assert len(ax.get_yticks()) == 0

#---------------------------------------------------------------------------------------------------------------------------
def test_configure_axes_sets_radial_limits(ax):

    # ax.set_ylim(minimum, maximum)	    Définir les limites radiales
    # ax.get_ylim()	                    Récupérer les limites radiales

    # Contrairement à get_xticks() et get_yticks(), get_ylim() renvoie un tuple de deux valeurs.
    # ax.set_ylim(0, 2)
    # print(ax.get_ylim()) => (0.0, 2.0)

    # Arrange
    chart_style = ChartStyle(outer_radius=1.5)
    theta_offset = 90
    ax.set_ylim(0.2, 2.0)

    # Act
    configure_axes(ax, theta_offset, chart_style)

    # Assert
    # Comment récupérer la limite maximale attendue depuis chart_style ?
    # ax.set_ylim(0, chart_style.radial_limit) => Fixe les limites radiales
    assert ax.get_ylim() == pytest.approx((0, chart_style.radial_limit))  # Comparer un tuple contenant des flottants : pytest.approx()

#---------------------------------------------------------------------------------------------------------------------------
def test_configure_axes_hides_polar_spine(ax):

    # Qu'est-ce qu'une spine ?
    # Dans Matplotlib, les spines sont les bordures qui délimitent la zone de dessin.

    # Bordure visible : set_visible(True)
    # Bordure masquée : set_visible(False)

    # "ax.spines[""polar""]"	    Accéder à la bordure polaire
    # .set_visible(True)	        Rendre la bordure visible
    # .set_visible(False)	        Masquer la bordure
    # .get_visible()	            Récupérer son état de visibilité (booléen)

    # Arrange
    chart_style = ChartStyle()
    theta_offset = 90
    ax.spines["polar"].set_visible(True) # Rendre la bordure visible

    # Act
    configure_axes(ax, theta_offset, chart_style)

    # Assert : comment vérifier que la bordure n'est plus visible ?
    assert not ax.spines["polar"].get_visible()

#---------------------------------------------------------------------------------------------------------------------------
def test_configure_axes_sets_theta_offset(ax):

    # ax.set_theta_offset(angle)	Définir le décalage en radians
    # ax.get_theta_offset()	        Récupérer le décalage en radians

    # Arrange
    chart_style = ChartStyle()
    theta_offset = 90
    ax.set_theta_offset(0)
    # Permet d'imposer explicitement un état initial différent de l'état attendu,
    # même si Matplotlib utilise déjà un décalage nul par défaut.

    # Act
    configure_axes(ax, theta_offset, chart_style)

    # Assert : theta_offset = 90° (pi/2 rad)
    assert ax.get_theta_offset() == pytest.approx(math.pi/2)


#---------------------------------------------------------------------------------------------------------------------------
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


# Objet graphique	        Propriétés à vérifier
# Line2D	                Couleur, épaisseur
# Text	                    Couleur, taille, famille, style et graisse de police
# PathCollection	        Couleurs, taille, épaisseur et forme du marqueur

# Méthode	                    Information récupérée
# get_color()	                Couleur de la ligne
# get_linewidth()	            Épaisseur de la ligne