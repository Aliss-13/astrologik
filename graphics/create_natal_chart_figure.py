import matplotlib.pyplot as plt


from models import NatalChart

from graphics.style import ChartStyle

from graphics.geometry import get_theta_offset, get_chart_angles
from graphics.drawing import (configure_axes, draw_chart_angles_axis_cross, draw_circles, draw_graduations,
                              draw_houses_separations_and_numbers, draw_planetary_aspects, draw_planetary_positions,
                              draw_zodiac_separations_and_glyphs)

from matplotlib.figure import Figure




def create_natal_chart_figure(natal_chart: NatalChart, chart_style: ChartStyle = ChartStyle()) -> Figure:
    # chart_style	Nom du paramètre
    # : ChartStyle	Annotation de type
    # = ChartStyle()	Instance utilisée par défaut

    # La valeur par défaut est créée une seule fois, lors de la définition de la fonction, et non à chaque appel.
    # C'est précisément pour cette raison qu'il est généralement déconseillé d'utiliser des objets mutables comme valeurs par défaut.
    # Mais notre ChartStyle est protégé par frozen=True, et ses palettes par MappingProxyType.
    # Nous pouvons donc partager cette instance entre les appels sans risque de modification accidentelle.

    # Récupération des données astrologiques ========================================
    positions = natal_chart.positions

    ascendant = natal_chart.ascendant
    descendant = natal_chart.descendant
    medium_coeli = natal_chart.medium_coeli
    imum_coeli = natal_chart.imum_coeli

    houses_longitudes = natal_chart.houses_longitudes

    aspects = natal_chart.aspects

    # Calcul de l'orientation ========================================================
    theta_offset = get_theta_offset(ascendant)

    # Création de la figure ==========================================================

    # - {"projection": "polar"} est un dictionnaire indiquant que nous souhaitons utiliser une projection polaire.

    # plt.subplots retourne un tuple : fig = result[0] et ax = result[1]
    # Pourquoi « subplots » au pluriel ? Parce qu'une même figure peut contenir plusieurs graphiques.
    # Tu peux notamment indiquer le nombre de lignes et de colonnes souhaitées :
    # fig, axes = plt.subplots(nrows=2, ncols=3) par défaut, (nrows=1, ncols=1)

    # Retrouver les axes depuis la figure
    # Une figure conserve les références aux objets Axes qu'elle contient dans son attribut axes.
    # fig, ax = plt.subplots()
    # print(fig.axes) => Cet attribut contient une liste des axes de la figure.

    # Les principaux paramètres de plt.subplots()
    # nrows	        Nombre de lignes de graphiques
    # ncols	        Nombre de colonnes de graphiques
    # figsize	    Dimensions de la figure
    # dpi	        Résolution
    # facecolor	    Couleur de fond de la figure
    # subplot_kw	Configuration des objets Axes
    # sharex	    Partage de l'axe des abscisses
    # sharey	    Partage de l'axe des ordonnées
    # layout	    Organisation des espaces et des marges
    # Petite subtilité technique : certains paramètres,
    # comme figsize, dpi et facecolor, sont reçus par plt.subplots()
    # via **fig_kw, puis transmis à la fonction de création de la figure.


    fig, ax = plt.subplots(
        figsize=chart_style.figure_size,
        subplot_kw={"projection": "polar"}
    )

    # Personnalisation des axes =======================================================
    configure_axes(ax, theta_offset, chart_style)

    # Tracé des axes astrologiques ====================================================
    chart_angles = get_chart_angles(ascendant, descendant, medium_coeli, imum_coeli)
    draw_chart_angles_axis_cross(ax, chart_angles, chart_style)

    # Tracé des cercles ===============================================================
    draw_circles(ax, chart_style)

    # Tracé du zodiaque ===============================================================
    draw_zodiac_separations_and_glyphs(ax, chart_style)

    # Tracé des graduations zodiacales ================================================
    draw_graduations(ax, chart_style)

    # Tracé des maisons================================================================
    draw_houses_separations_and_numbers(ax, houses_longitudes, chart_style)

    # ======================================== Tracé des aspects ======================
    draw_planetary_aspects(ax, aspects, positions, chart_style)

    # ==================== Tracé des planètes et de leurs repères =====================
    draw_planetary_positions(ax, positions, chart_style)

    # ======================================== Retour figure ========================================
    return fig