import math
import pytest

from graphics.style import ChartStyle
from graphics.drawing import configure_axes


# python -m pytest tests/graphics/drawing/test_configure_axes.py -v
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