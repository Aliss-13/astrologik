from matplotlib.projections.polar import PolarAxes
import math
import numpy as np

from graphics.style import ChartStyle
from graphics.geometry import get_circle_angles
from numerical.solvers import resolve_angular_collisions

# Je placerais ax systématiquement en premier paramètre et chart_style en dernier.
# ===================================== CONSTANTES GRAPHIQUES =====================================

PLANET_SYMBOLS = {
    "Soleil": "☉",
    "Lune": "☽",
    "Mercure": "☿",
    "Vénus": "♀",
    "Mars": "♂",
    "Jupiter": "♃",
    "Saturne": "♄",
    "Uranus": "♅",
    "Neptune": "♆",
    "Pluton": "♇"
}

ZODIAC_GLYPHS = [
    "♈",  # Bélier
    "♉",  # Taureau
    "♊",  # Gémeaux
    "♋",  # Cancer
    "♌",  # Lion
    "♍",  # Vierge
    "♎",  # Balance
    "♏",  # Scorpion
    "♐",  # Sagittaire
    "♑",  # Capricorne
    "♒",  # Verseau
    "♓"   # Poissons
]

HOUSE_NUMBERS = {
    1: "I",
    2: "II",
    3: "III",
    4: "IV",
    5: "V",
    6: "VI",
    7: "VII",
    8: "VIII",
    9: "IX",
    10: "X",
    11: "XI",
    12: "XII"
}

# ======================================== Configuration des axes ========================================

def configure_axes(
    ax: PolarAxes,
    theta_offset: float,
    chart_style: ChartStyle
) -> None:

    ax.grid(False)                                          # Désactive le quadrillage
    ax.set_xticks([])                                       # Supprime les graduations angulaires
    ax.set_yticks([])                                       # Supprime les graduations radiales

    ax.set_ylim(0, chart_style.radial_limit)                # Fixe les limites radiales
    # chart_style.radial_limit calcule la limite radiale.
    # ax.set_ylim() applique cette limite au graphique.

    ax.spines["polar"].set_visible(False)                   # Masque la bordure de notre projection polaire

    # ----------------------------------- ax.spines -----------------------------------------------
    # Les spines sont les bordures qui délimitent une zone de dessin.
    # Pour masquer la bordure de notre projection polaire :
    # ax.spines["polar"].set_visible(False)
    # Tu peux ajouter cette instruction dans ta partie consacrée à la personnalisation des axes.
    # ----------------------------------------------------------------------------------------------

    ax.set_theta_offset(math.radians(theta_offset))
    # Élément	    Signification
    # theta	        Coordonnée angulaire
    # offset	    Décalage
    # angle	        Décalage angulaire exprimé en radians

    # Cette méthode modifie l'orientation de l'ensemble de la projection polaire.
    # Elle s'applique donc automatiquement aux cercles, aux séparations, aux glyphes et aux futurs tracés des maisons et des aspects.
    # offset = 180°- ascendant

# ======================================== Tracé de la croix des Angles ========================================

def draw_chart_angles_axis_cross(
    ax: PolarAxes,
    chart_angles: dict[str, float],
    chart_style: ChartStyle
) -> None:

    for name, longitude_rad in chart_angles.items():

        # Afficher l'abréviation à l'extérieur du cercle
        ax.text(
            longitude_rad,
            chart_style.axis_cross_label_radius,
            name,
            fontfamily=chart_style.axis_cross_fontfamily,
            fontstyle=chart_style.axis_cross_fontstyle,
            fontweight=chart_style.axis_cross_fontweight,
            fontsize=chart_style.axis_cross_fontsize,
            color=chart_style.axis_cross_fontcolor,
            ha="center",
            va="center",
        )

        # Tracer le segment radial correspondant
        ax.plot(
            [longitude_rad, longitude_rad],
            [chart_style.central_radius, chart_style.outer_radius],
            linewidth=chart_style.axis_cross_linewidth,
            color=chart_style.axis_cross_linecolor,
            zorder=4)

        # Tracer le repère correspondant sur le cercle externe
        ax.scatter(
            longitude_rad,
            chart_style.outer_radius,
            marker=chart_style.axis_cross_marker_shape,
            s=chart_style.axis_cross_marker_size,
            facecolors=chart_style.axis_cross_marker_facecolor,
            edgecolors=chart_style.axis_cross_marker_edgecolor,
            linewidth=chart_style.axis_cross_marker_linewidth,
            zorder=7)

            # Paramètre	(dans style.py)     Utilité
            # "marker=""o"""	            Forme circulaire
            # s=30	                        Surface du marqueur en points²
            # "facecolors=""white"""	    Intérieur blanc
            # "edgecolors=""red"""	        Contour rouge
            # linewidth=1	                Épaisseur du contour
            # zorder=7	                    Affichage au-dessus des lignes

# ======================================== Tracé des cercles ========================================

def draw_circles(
    ax: PolarAxes,
    chart_style: ChartStyle
    ) -> None:

    angles = get_circle_angles()

    little_radii = [chart_style.central_radius] * len(angles)
    ax.plot(
        angles,
        little_radii,
        linewidth=chart_style.central_radius_linewidth,
        color=chart_style.central_radius_color
        )

    houses_radii = [chart_style.houses_inner_radius] * len(angles)
    ax.plot(
        angles,
        houses_radii,
        linewidth=chart_style.houses_inner_radius_linewidth,
        color=chart_style.houses_inner_radius_color
        )

    graduation_radii = [chart_style.graduation_inner_radius] * len(angles)
    ax.plot(
        angles,
        graduation_radii,
        linewidth=chart_style.graduation_inner_radius_linewidth,
        color=chart_style.graduation_inner_radius_color
        )

    inner_radii = [chart_style.zodiac_inner_radius] * len(angles)
    ax.plot(
        angles,
        inner_radii,
        linewidth= chart_style.zodiac_inner_radius_linewidth,
        color=chart_style.zodiac_inner_radius_color
        )

    outer_radii = [chart_style.outer_radius] * len(angles)
    ax.plot(
        angles,
        outer_radii,
        linewidth=chart_style.outer_radius_linewidth,
        color=chart_style.outer_radius_color
        )

    #------------------------------------ ax.plot() ------------------------------------------------------------------
    # Contrairement à scatter(), qui dessine des points indépendants, plot() relie les points entre eux.
    # ax.plot(angles, radii)
    # Pour dessiner notre premier cercle, nous allons donc lui fournir une succession de points très rapprochés.

    # Cercle	    Origine
    # Bleu	        ax.plot(angles, inner_radii)
    # Orange	    ax.plot(angles, outer_radii)
    # Noir	        Bordure automatique de la projection polaire
    # Matplotlib possède une palette de couleurs par défaut.
    # Il attribue automatiquement une couleur différente à chaque appel à plot() dans ton cas.
    # Quant au cercle noir, c'est la bordure de notre zone de dessin, située à la limite radiale de 1,2.
    #-------------------------------------------------------------------------------------------------------------------

# ======================================== Tracé des séparations et glyphes du zodiaque ===============================

def draw_zodiac_separations_and_glyphs(
    ax: PolarAxes,
    chart_style: ChartStyle
    ) -> None:

    # Douze lignes de séparation des symboles du zodiaque.
    # Chaque ligne devra partir du rayon 0.75 et rejoindre le rayon outer_radius, à l'angle correspondant à la longitude de son signe.
    for degree in range(0, 331, 30):

        angle = math.radians(degree)

        ax.plot(
            [angle, angle],
            [chart_style.zodiac_inner_radius, chart_style.outer_radius],
            color=chart_style.zodiac_line_color,
            linewidth=chart_style.zodiac_linewidth
            )


    # Affichage des symboles du zodiaque.
    for index, glyph in enumerate(ZODIAC_GLYPHS):

        degree = index * 30 + 15
        angle = math.radians(degree)

        ax.text(
            angle,
            chart_style.zodiac_radius,
            glyph,
            bbox=chart_style.glyph_bbox,
            fontsize=chart_style.zodiac_glyphs_fontsize,
            color=chart_style.zodiac_glyphs_fontcolor,
            ha="center",
            va="center",
            zorder=6)

# ======================================== Tracé des graduations ========================================

def draw_graduations(
    ax: PolarAxes,
    chart_style: ChartStyle
    ) -> None:

    for degree in range(360):
        angle = math.radians(degree)

        # Graduation	 Longueur proposée
        if degree % 30 == 0:
            graduation_length = chart_style.graduation_length_30
        elif degree % 10 == 0:
            graduation_length = chart_style.graduation_length_10
        elif degree % 5 == 0:
            graduation_length = chart_style.graduation_length_5
        else:
            graduation_length = chart_style.graduation_length_1

        ax.plot(
            [angle, angle],
            [chart_style.zodiac_inner_radius - graduation_length, chart_style.zodiac_inner_radius],
            linewidth=chart_style.graduation_linewidth,
            color=chart_style.graduation_color
            )

# ======================================== Tracé des séparations et des numéros des maisons ========================================

def draw_houses_separations_and_numbers(
    ax: PolarAxes,
    houses_longitudes : tuple[float, ...] | None,
    chart_style: ChartStyle
    ) -> None:

    if houses_longitudes is not None:

    # Douze lignes de séparation des maisons.
    # Chaque ligne devra partir du rayon 0.25 et rejoindre le rayon inner_radius, à l'angle correspondant à la longitude de sa cuspide.
        for house_longitude in houses_longitudes:

            angle = math.radians(house_longitude)

            ax.plot(
                [angle, angle],
                [chart_style.central_radius, chart_style.graduation_inner_radius],
                color=chart_style.house_line_color,
                linewidth=chart_style.house_linewidth
                )

        # Affichage du numéro des maisons.
        for index, house_longitude in enumerate(houses_longitudes):
            start = house_longitude
            end = houses_longitudes[(index + 1)% len(houses_longitudes)]

            arc = (end - start) % 360
            center = (start + arc / 2) % 360
            # Le premier modulo garantit une amplitude positive lors du passage par 0°.
            # Le second ramène le centre dans l'intervalle de 0° inclus à 360° exclu.

            angle = math.radians(center)

            ax.text(
                angle,
                chart_style.houses_numbers_radius,
                HOUSE_NUMBERS[index + 1],
                color=chart_style.house_number_fontcolor,
                fontfamily=chart_style.house_number_fontfamily,
                fontsize=chart_style.house_number_fontsize,
                ha="center",
                va="center"
            )

# ======================================== Tracé des aspects planétaires ========================================

def draw_planetary_aspects(
    ax: PolarAxes,
    aspects : list[dict[str, str | float]],
    positions : dict[str, float],
    chart_style: ChartStyle
    ) -> None:


    # Relier les glyphes planétaires selon les aspects
    for aspect in aspects:

        planet_1 = aspect["planet_1"]
        planet_2 = aspect["planet_2"]
        planet_1_longitude_rad = math.radians(positions[planet_1])
        planet_2_longitude_rad = math.radians(positions[planet_2])

        aspect_name = aspect["aspect"]

        ax.plot(
            [planet_1_longitude_rad, planet_2_longitude_rad],
            [chart_style.central_radius, chart_style.central_radius],
            linewidth=chart_style.aspect_linewidth,
            color=chart_style.aspects_colors[aspect_name]
            )

# ======================================== Tracé des repères et glyphes planétaires ========================================

def draw_planetary_positions(
    ax: PolarAxes,
    positions : dict[str, float],
    chart_style: ChartStyle
    ) -> None:

    display_positions = resolve_angular_collisions(positions, minimum_separation=15.0, tolerance=0.001, max_iterations=500)

    for planet, longitude in display_positions.items():

        # Conversion des degrés en radians
        longitude_radians = math.radians(longitude)

        # Récupération du glyphe correspondant
        glyph = PLANET_SYMBOLS[planet]

        # Positionnement et personnalisation du glyphe
        ax.text(
            longitude_radians,
            chart_style.planet_radius,
            glyph,
            fontsize=chart_style.planet_fontsize,
            color=chart_style.planets_colors[planet],
            bbox=chart_style.glyph_bbox,
            ha="center",
            va="center",
            zorder=6
        )

        #---------------------------------- bbox --------------------------------------------------------------------
        # C'est un paramètre de ax.text() auquel nous transmettons un dictionnaire de propriétés graphiques.
        # bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.5}

        # Propriété	        Rôle
        # facecolor	        Couleur du fond
        # edgecolor	        Couleur de la bordure
        # pad	            Marge intérieure autour du texte

        # Il faudra également que le zorder du texte soit supérieur à celui des lignes.
        #--------------------------------------------------------------------------------------------------------------

    # Repères planétaires
    # Chaque ligne devra partir du rayon 0.55 et rejoindre le rayon 0.60, à l'angle correspondant à la longitude de la planète.

    for name, longitude in positions.items():

        longitude_radians = math.radians(longitude)

        # display_longitude
        display_longitude = display_positions[name]
        display_longitude_radians = math.radians(display_longitude)

        ax.plot(
            [longitude_radians, longitude_radians],
            [chart_style.planet_arc_radius, chart_style.houses_inner_radius],
            color=chart_style.planets_colors[name],
            linewidth=chart_style.planet_marker_linewidth,
            zorder=6
            )

    #---------------------------------- linspace() -----------------------------------------------------------------------------------
    # La fonction qui nous intéresse appartient à NumPy : linspace().
    # import numpy as np
    # angles = np.linspace(10, 20, 5)
    # print(angles) => [10.  12.5  15.  17.5  20.]
    #
    # Elle prend trois arguments principaux :
    # np.linspace(start, stop, num)
    # - start : valeur de départ.
    # - stop : valeur d'arrivée, incluse par défaut.
    # - num : nombre de valeurs à générer.
    # Autre avantage : contrairement à range(), elle peut générer une suite décroissante sans que nous ayons à préciser le pas.
    #----------------------------------------------------------------------------------------------------------------------------------

        signed_distance = (display_longitude - longitude + 180) % 360 - 180

        arc_end_longitude = longitude + signed_distance
        arc_end_longitude_radians = math.radians(arc_end_longitude)

        arc_angles = np.linspace(
            start=longitude_radians,
            stop=arc_end_longitude_radians,
            num=50
        )

        arc_radii = [chart_style.planet_arc_radius] * len(arc_angles)

        ax.plot(
            arc_angles,
            arc_radii,
            color=chart_style.planets_colors[name],
            linewidth=chart_style.planet_marker_linewidth,
            zorder=6
            )

        ax.plot(
            [display_longitude_radians, display_longitude_radians],
            [chart_style.planet_arc_radius, chart_style.planet_marker_end_radius],
            color=chart_style.planets_colors[name],
            linewidth=chart_style.planet_marker_linewidth,
            zorder=6
        )

        #---------------------------------- zorder ----------------------------------------------------------------
        # Matplotlib possède un paramètre permettant de définir l'ordre de superposition des éléments graphiques :
        # zorder.
        # Plus la valeur de zorder est élevée, plus l'élément est dessiné au premier plan.
        #-----------------------------------------------------------------------------------------------------------