import math
import pytest
import matplotlib.pyplot as plt
import xml.etree.ElementTree as ET # module permettant d'analyser des documents XML, directement dans la bibliothèque standard

from matplotlib.figure import Figure
from matplotlib.projections.polar import PolarAxes

from dataclasses import replace

from models import NatalChart, Location, ChartParameters
from graphics.style import ChartStyle

from graphics.create_natal_chart_figure import create_natal_chart_figure


# python -m pytest tests/integration/test_create_natal_chart_figure.py -v

# Ce test vérifie la composition globale de la figure.
# Il ne vérifie pas individuellement la géométrie ou le style de chaque objet graphique.
# Ces vérifications relèvent des tests unitaires.


@pytest.fixture
def natal_chart_for_test(): # Construire et retourner les données astrologiques synthétiques.

    location_for_test = Location(
        location_name="Tokyo",
        latitude=35.6895,
        longitude=139.6917
    )

    chart_parameters_for_test = ChartParameters(
        start_time="2020-07-15 09:00",
        start_time_utc="2020-07-15 00:00",
        location=location_for_test,
        timezone_name="Asia/Tokyo",
        domification_choice="2",
        orb=5.0
    )

    natal_chart_for_test = NatalChart(
        chart_parameters=chart_parameters_for_test,
        positions={
            "Soleil": 0.0,
            "Mars": 90.0,
            "Jupiter": 180.0
        },
        ascendant=30,
        descendant=210,
        medium_coeli=300,
        imum_coeli=120,
        aspects= [
            {
                "planet_1": "Soleil",
                "planet_2": "Mars",
                "aspect": "Carré",
                "distance": 90,
                "effective_orb": 0
            },

            {
                "planet_1": "Soleil",
                "planet_2": "Jupiter",
                "aspect": "Opposition",
                "distance": 180,
                "effective_orb": 0
            },

            {
                "planet_1": "Jupiter",
                "planet_2": "Mars",
                "aspect": "Carré",
                "distance": 90,
                "effective_orb": 0
            }
        ],
        houses_longitudes=(30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330, 0),
        planets_in_houses={
            "Soleil": 12,
            "Mars": 3,
            "Jupiter": 6
        },
        houses_error=None,
        ascendant_error=None
    )

    return natal_chart_for_test


@pytest.fixture
def figure_for_test(natal_chart_for_test):
# Créer la figure à partir de ces données, la transmettre au test et la fermer ensuite.

# Le yield va nous permettre de séparer les deux phases de notre fixture :

    fig = create_natal_chart_figure(natal_chart_for_test)
    # 1. Setup : préparation - Création de la figure avec create_natal_chart_figure().

    yield fig
    # 2. yield figure - Transmission de la figure au test. Exécution des assertions.

    plt.close(fig)
    # 3. Teardown : nettoyage - Fermeture de la figure avec plt.close(figure), même si une assertion échoue.

#--------------------------------------------------------------------------------------------------------------------------------
def test_create_natal_chart_figure_returns_figure(figure_for_test):

    assert isinstance(figure_for_test, Figure)
    # isinstance(objet, classe)
    # Cette fonction retourne True si l'objet est une instance de la classe indiquée
    # ou de l'une de ses sous-classes, et False sinon.

#--------------------------------------------------------------------------------------------------------------------------------
def test_create_natal_chart_figure_polar_axes(figure_for_test):

    assert len(figure_for_test.axes) == 1                 # La liste contient exactement un élément.	len()
    assert isinstance(figure_for_test.axes[0], PolarAxes) # Son premier élément est une instance de PolarAxes.	isinstance()

    # Retrouver les axes depuis la figure
    # Une figure conserve les références aux objets Axes qu'elle contient dans son attribut axes.
    # print(fig.axes) => Cet attribut contient une [LISTE] des axes de la figure : objets Axes.

#--------------------------------------------------------------------------------------------------------------------------------
def test_create_natal_chart_figure_theta_offset(figure_for_test, natal_chart_for_test):
    # Une fonction de test peut demander plusieurs fixtures, même lorsque celles-ci dépendent les unes des autres.
    # Par défaut, Pytest exécute une fixture une seule fois par test et met son résultat en cache.
    # figure_for_test et cette fonction de test utilisent donc la même instance de natal_chart_for_test.

    assert len(figure_for_test.axes) == 1

    polar_axes = figure_for_test.axes[0] # Récupérer l'objet PolarAxes depuis la figure.

    theta_offset_deg = 180 - natal_chart_for_test.ascendant
    theta_offset_rad = math.radians(theta_offset_deg)

    actual_theta_offset = polar_axes.get_theta_offset()
    # Ton objet polar_axes est une instance de PolarAxes.
    # Il possède donc des méthodes permettant de consulter sa configuration.
    # Matplotlib propose souvent deux méthodes complémentaires :
    # get_theta_offset() retourne le décalage angulaire en radians.
    # set_theta_offset() attend également une valeur en radians.

    assert actual_theta_offset == pytest.approx(theta_offset_rad) # Comparer la valeur réelle à la valeur attendue.

#--------------------------------------------------------------------------------------------------------------------------------
def test_create_natal_chart_figure_contains_all_elements(figure_for_test):

    # Nous allons donc comptabiliser les objets graphiques présents dans notre PolarAxes.
    # Éléments graphiques	    lines	    texts	    collections
    # Axes ASC, DESC, MC, IC	4	        4	        4
    # Cercles	                5	        0	        0
    # Zodiaque	                12	        12	        0
    # Graduations	            360	        0	        0
    # Maisons	                12	        12	        0
    # Aspects (3)	            3	        0	        0
    # Planètes (3)	            9	        3	        0
    # Total attendu	            405	        31	        4

    assert len(figure_for_test.axes) == 1

    polar_axes = figure_for_test.axes[0]

    assert len(polar_axes.lines) == 405
    assert len(polar_axes.texts) == 31
    assert len(polar_axes.collections) == 4

#--------------------------------------------------------------------------------------------------------------------------------
def test_create_natal_chart_figure_without_houses(natal_chart_for_test):

# replace() ----------------------------------------------------------------------------------------------------------------

# Passons maintenant à notre thème sans maisons. Pour utiliser replace(), voici sa syntaxe générale :
# from dataclasses import replace
# nouvel_objet = replace(objet_initial, attribut=nouvelle_valeur)

# Dans notre cinquième test, nous souhaitons obtenir une nouvelle instance de NatalChart avec :
# - houses_longitudes à None ;
# - planets_in_houses à None ;
# - houses_error contenant un message d'erreur.
# Tous les autres attributs doivent rester identiques.

# Petite précision : replace() crée une nouvelle instance, mais ne réalise pas une copie profonde des attributs conservés.
# Les dictionnaires et les listes non remplacés restent donc partagés entre les deux instances.
# Ce n'est pas gênant ici, puisque nous ne les modifions pas.
# ----------------------------------------------------------------------------------------------------------------------------

    natal_chart_without_houses = replace(
        natal_chart_for_test,
        houses_longitudes=None,
        planets_in_houses=None,
        houses_error="Crise de l'immobilier : pas de maisons !")

    figure_wo_houses = create_natal_chart_figure(natal_chart_without_houses)

    # Nouvelle notion Python : try...finally-------------------------------------------------------------

    # Principe général à retenir : le code responsable de la création d'une ressource doit également prévoir sa libération.

    # Il nous reste donc un point important à traiter : la fermeture de la figure.

    # Ce point n'était pas nécessaire pour les fonctions de test précédentes
    # grâce à la fixture figure_for_test avec yield (qui se charge du nettoyage)

    # Imaginons que tu ajoutes simplement cette instruction à la fin de ton test :
    # plt.close(figure_wo_houses)
    # Que se passerait-il si l'une de tes assertions échouait avant d'atteindre cette instruction ?
    # Test réussi: Assertion 1 ✓, Assertion 2 ✓, Assertion 3 ✓, plt.close() ✓  => Figure fermée
    # Test échoué: Assertion 1 ✓, Assertion 2 ✗, Assertion 3 Ø, plt.close() Ø   => Figure laissée ouverte
    # Une assertion échouée déclenche une exception AssertionError.
    # L'exécution normale de la fonction est alors interrompue.
    # C'est précisément le problème que permet de résoudre finally.

    # Syntaxe générale
    # try:
    #       Instructions à exécuter
    # finally:
    #       Instructions de nettoyage

    # Le bloc finally est exécuté, que le bloc try se termine normalement ou qu'une exception survienne.

    # finally n'intercepte pas l'exception. Si le nettoyage se déroule normalement, l'exception initiale continue de se propager.
    # Le test échoue toujours, mais le nettoyage est effectué avant que l'exception se propage.

    # Un bloc try...finally peut être utilisé sans bloc except.
    # Il permet de garantir le nettoyage sans intercepter l'exception.

    # La protection commence à l'entrée dans le bloc try :
    # la création de notre figure doit donc avoir réussi au préalable.
    # ----------------------------------------------------------------------------------------------------

    try:
        assert len(figure_wo_houses.axes) == 1

        polar_axes = figure_wo_houses.axes[0]

        # Maisons (12 séparations et 12 chiffres romains) à 0
        assert len(polar_axes.lines) == 393     # lines: 405-12 = 393
        assert len(polar_axes.texts) == 19      # texts: 31-12=19
        assert len(polar_axes.collections) == 4

    finally:
        plt.close(figure_wo_houses)

#--------------------------------------------------------------------------------------------------------------------------------
def test_create_natal_chart_figure_no_ascendant(natal_chart_for_test):

# Nous voulons vérifier deux comportements :
# - Les quantités d'objets graphiques sont adaptées à cette configuration.
# - Le décalage angulaire par défaut est de 180°.

    natal_chart_without_ascendant = replace(
        natal_chart_for_test,
        ascendant=None,
        descendant=None,
        houses_longitudes=None,
        planets_in_houses=None,
        ascendant_error="L'ascendant n'a pas envie d'être calculé, il est parti. Bye sis.",
        houses_error="Crise de l'immobilier : pas de maisons !"
    )

    figure_wo_ascendant = create_natal_chart_figure(natal_chart_without_ascendant)

    try: # Il faut commencer le bloc try immédiatement après la création de la figure.

        assert len(figure_wo_ascendant.axes) == 1
        # cette assertion vérifie la présence d'un unique espace de tracé, mais pas son type PolarAxes.
        # C'est notre deuxième test qui vérifie spécifiquement ce type.

        polar_axes = figure_wo_ascendant.axes[0]    # on récupère l'espace de tracé

        actual_theta_offset = polar_axes.get_theta_offset()
        assert actual_theta_offset == pytest.approx(math.pi)

        assert len(polar_axes.lines) == 391         # lines: 405-12-2 = 391
        assert len(polar_axes.texts) == 17          # texts: 31-12-2 = 17
        assert len(polar_axes.collections) == 2     # collections: 4-2 = 2

    finally:
        plt.close(figure_wo_ascendant)

#--------------------------------------------------------------------------------------------------------------------------------
def test_create_natal_chart_figure_with_planetary_collisions(natal_chart_for_test):

    chart_style = ChartStyle()

    positions_with_collisions = {
        "Soleil": 90.0,
        "Mars": 90.0,
        "Jupiter": 180.0
    }

    aspects_with_collisions = [
        {
            "planet_1": "Soleil",
            "planet_2": "Mars",
            "aspect": "Conjonction",
            "distance": 0,
            "effective_orb": 0
        },

        {
            "planet_1": "Soleil",
            "planet_2": "Jupiter",
            "aspect": "Carré",
            "distance": 90,
            "effective_orb": 0
        },

        {
            "planet_1": "Jupiter",
            "planet_2": "Mars",
            "aspect": "Carré",
            "distance": 90,
            "effective_orb": 0
        }
    ]

    planets_in_houses_with_collisions = {
        "Soleil": 3,
        "Mars": 3,
        "Jupiter": 6
    }

    natal_chart_with_collisions = replace(
        natal_chart_for_test,
        positions=positions_with_collisions,
        aspects=aspects_with_collisions,
        planets_in_houses=planets_in_houses_with_collisions
    )

    figure_with_collisions = create_natal_chart_figure(natal_chart_with_collisions, chart_style)

    try:

        assert len(figure_with_collisions.axes) == 1

        polar_axes = figure_with_collisions.axes[0]    # on récupère l'espace de tracé

        assert len(polar_axes.lines) == 405        # lines: 405
        assert len(polar_axes.texts) == 31          # texts: 31
        assert len(polar_axes.collections) == 4     # collections: 4

        # Un objet Text possède notamment deux méthodes que nous avons déjà utilisées :
        # get_text()	    Le contenu textuel (str)
        # get_position()	Les coordonnées (theta, radius)

        # Filtrer les objets Text selon leur contenu textuel.
        # On conserve les objets eux-mêmes, et non les chaînes
        # de caractères, afin de pouvoir accéder à leurs méthodes.

        planetary_glyphs = ["☉", "♂", "♃"]
        planetary_texts = []

        for item in polar_axes.texts:   # item	Text	L'objet graphique Matplotlib
            text = item.get_text()      # text	str	    Le caractère affiché, par exemple "☉"

            if text in planetary_glyphs:
                planetary_texts.append(item) # planetary_texts	list[Text]	Les objets graphiques sélectionnés

        assert len(planetary_texts) == 3
        # La longueur de planetary_texts vérifie le nombre de glyphes.
        # L'égalité des ensembles vérifie leur identité sans tenir compte de leur ordre.

        labels = set()
        for text in planetary_texts:
            label = text.get_text()
            labels.add(label)
        assert labels == set(planetary_glyphs)
        # Ces deux assertions combinées garantissent que chaque glyphe attendu est présent exactement une fois.

        expected_display_positions = {
            "☉": 82.5,
            "♂": 97.5,
            "♃": 180
        }

        for planetary_text in planetary_texts:
            glyph = planetary_text.get_text()

            expected_longitude = expected_display_positions[glyph]
            expected_longitude_rad = math.radians(expected_longitude)

            planetary_text_position = planetary_text.get_position() # (angle_en_radians, rayon)

            assert planetary_text_position == pytest.approx((expected_longitude_rad, chart_style.planet_radius))

    finally:
        plt.close(figure_with_collisions)

#--------------------------------------------------------------------------------------------------------------------------------
def test_create_natal_chart_figure_custom_size(natal_chart_for_test):

    # La classe Figure possède la méthode suivante : figure.get_size_inches()
    # Elle retourne un tableau NumPy contenant deux valeurs : la largeur et la hauteur en pouces.

    chart_style = ChartStyle(figure_size=(12, 8))
    # On choisit volontairement des dimensions non carrées pour détecter une éventuelle inversion largeur/hauteur.

    figure = create_natal_chart_figure(natal_chart_for_test, chart_style)

    try:
        size = figure.get_size_inches()
        assert size == pytest.approx(chart_style.figure_size)

    finally:
        plt.close(figure)

#--------------------------------------------------------------------------------------------------------------------------------
def test_create_natal_chart_figure_custom_style(natal_chart_for_test):

    # Nous voulons nous assurer que create_natal_chart_figure() transmet correctement notre instance personnalisée
    # de ChartStyle aux différentes fonctions de dessin.

    # Je propose de vérifier trois propriétés représentatives :
    # outer_radius=1.5	                configure_axes()
    # zodiac_glyphs_fontsize=30	        draw_zodiac_separations_and_glyphs()
    # planet_fontsize=25	            draw_planetary_positions()

    chart_style = ChartStyle(
        outer_radius=1.5,
        zodiac_glyphs_fontsize=30,
        planet_fontsize=25
    )

    figure = create_natal_chart_figure(natal_chart_for_test, chart_style)

    try:
        #---------------------------------- Limite radiale ---------------------------------
        assert len(figure.axes) == 1
        polar_axes = figure.axes[0]

        radial_limits = polar_axes.get_ylim()
        radial_limit = radial_limits[1]
        assert radial_limit == pytest.approx(chart_style.radial_limit)

        # ax.set_ylim(minimum, maximum)	    Définir les limites radiales
        # ax.get_ylim()	                    Récupérer les limites radiales

        # get_ylim() renvoie un tuple de deux valeurs.
        # ax.set_ylim(0, 2)
        # Limite radiale minimale	0
        # Limite radiale maximale	chart_style.radial_limit
        # print(ax.get_ylim()) => (0.0, 2.0)

        #---------------------------------- Glyphes zodiacaux ---------------------------------
        expected_glyphs = [
            "♈", "♉", "♊", "♋", "♌", "♍",
            "♎", "♏", "♐", "♑", "♒", "♓"]

        zodiac_texts = []

        for item in polar_axes.texts:   # item	Text	L'objet graphique Matplotlib
            text = item.get_text()      # text	str	    Le caractère affiché, par exemple "♒"

            if text in expected_glyphs:
                zodiac_texts.append(item) # zodiac_texts	list[Text]	Les objets graphiques sélectionnés

        assert len(zodiac_texts) == 12

        labels = set()

        for text in zodiac_texts:
            assert text.get_fontsize() == chart_style.zodiac_glyphs_fontsize
            label = text.get_text()
            labels.add(label)

        assert labels == set(expected_glyphs)

        #---------------------------------- Glyphes planétaires ---------------------------------
        expected_planetary_glyphs = ["☉", "♂", "♃"]
        planetary_texts = []

        for item in polar_axes.texts:   # item	Text	L'objet graphique Matplotlib
            text = item.get_text()      # text	str	    Le caractère affiché, par exemple "☉"

            if text in expected_planetary_glyphs:
                planetary_texts.append(item) # planetary_texts	list[Text]	Les objets graphiques sélectionnés

        assert len(planetary_texts) == 3

        labels = set()

        for text in planetary_texts:
            assert text.get_fontsize() == chart_style.planet_fontsize
            label = text.get_text()
            labels.add(label)

        assert labels == set(expected_planetary_glyphs)

    finally:
        plt.close(figure)

#--------------------------------------------------------------------------------------------------------------------------------
def test_create_natal_chart_figure_svg_export(figure_for_test, tmp_path):

    # Nous allons vérifier trois choses :
    # - Le fichier a bien été créé.
    # - Le fichier n'est pas vide.
    # - Son contenu constitue un document XML valide dont l'élément racine est svg.

    # Nouvelle notion Pytest : la fixture tmp_path --------------------------------------------------------------------------------
    # Nous ne voulons évidemment pas que chaque exécution de notre suite de tests dépose un fichier
    # carte_astrale.svg dans notre projet.

    # Pytest fournit heureusement une fixture intégrée appelée tmp_path.
    # Elle crée un répertoire temporaire propre à chaque test qui la demande et retourne un objet Path de la bibliothèque pathlib.
    # Répertoire temporaire Pytest -> Répertoire propre à notre test -> carte_astrale.svg
    # L'opérateur / permet de construire un chemin. Cette opération ne crée pas physiquement le fichier.
    # -----------------------------------------------------------------------------------------------------------------------------

    svg_path = tmp_path / "carte_astrale.svg"
    figure_for_test.savefig(svg_path, bbox_inches="tight")

    # Nouvelle méthode de pathlib : is_file().-------------------------------------------------------------------------------------
    # Permet de vérifier l'existence du fichier
    # Elle retourne un booléen :
    # Le chemin désigne un fichier existant	    True
    # Le chemin désigne un répertoire	        False
    # Le chemin n'existe pas	                False

    # Path.exists() vérifie l'existence d'un chemin.
    # Path.is_file() vérifie que le chemin désigne un fichier existant.
    # Path.is_dir() vérifie que le chemin désigne un répertoire existant.
    # -----------------------------------------------------------------------------------------------------------------------------

    assert svg_path.is_file() is True

    # Vérifier que le fichier n'est pas vide : méthode de pathlib : svg_path.stat() -----------------------------------------------
    # Path.stat() retourne un objet os.stat_result contenant les métadonnées du fichier.
    # Parmi ses attributs :
    # st_size	    Taille du fichier en octets
    # st_mtime	    Date de dernière modification
    # st_atime	    Date de dernier accès
    # st_mode	    Type et permissions du fichier
    # Attention : stat() est une méthode, tandis que st_size est un attribut de l'objet retourné.
    # -----------------------------------------------------------------------------------------------------------------------------

    file_size = svg_path.stat().st_size
    assert file_size > 0 # Une taille strictement supérieure à 0 garantit que le fichier n'est pas vide.

    # Un SVG est en réalité un document XML ----------------------------------------------------------------------------------------
    # Python dispose d'un module permettant d'analyser des documents XML, directement dans sa bibliothèque standard :
    # import xml.etree.ElementTree as ET
    # Aucune installation supplémentaire n'est nécessaire.
    # Nous allons découvrir deux méthodes :
    # ET.parse(chemin)	Lire et analyser un fichier XML, puis retourner un objet ElementTree
    # arbre.getroot()	Récupérer l'élément racine du document carte_astrale.svg

    # Structure simplifiée d'un document SVG.
    # ├── metadata
    # ├── defs
    # └── g
    # ├── path
    # └── …

    # Si le fichier contient du XML mal formé, ET.parse() déclenchera une exception ParseError,
    # ce qui fera automatiquement échouer notre test.
    # --------------------------------------------------------------------------------------------------------------------------

    tree = ET.parse(svg_path)   # l'arbre XML obtenu en analysant svg_path.
    root = tree.getroot()       # l'élément racine de cet arbre.

    # Nouvelle notion : les espaces de noms XML (namespaces) -------------------------------------------------------------------
    # Un document SVG déclare généralement son espace de noms dans sa balise racine :
    # <svg xmlns="http://www.w3.org/2000/svg">
    # Un espace de noms permet de distinguer des balises portant le même nom mais appartenant à des vocabulaires XML différents.
    # Lors de l'analyse du document, ElementTree représente les noms de balises selon cette convention : "{namespace}nom_de_balise"
    # print(type(tree))  <class 'xml.etree.ElementTree.ElementTree'>
    # print(type(root))  <class 'xml.etree.ElementTree.Element'>
    # print(root.tag)   {http://www.w3.org/2000/svg}svg

    # ET.parse() analyse le fichier XML et retourne un ElementTree.
    # getroot() retourne l'élément racine, de type Element.
    # L'attribut tag contient le nom qualifié de la balise.
    #
    # ElementTree représente les balises associées à un namespace sous la forme : "{namespace}nom_local".
    # Les accolades font partie de la chaîne de caractères.
    # Le namespace identifie le vocabulaire XML utilisé.
    # ---------------------------------------------------------------------------------------------------------------------------

    assert root.tag == "{http://www.w3.org/2000/svg}svg"