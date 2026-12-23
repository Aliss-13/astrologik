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
    # Création d'une figure en projection polaire
    # - {"projection": "polar"} est un dictionnaire indiquant que nous souhaitons utiliser une projection polaire.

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