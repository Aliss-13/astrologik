from dataclasses import dataclass, field

from types import MappingProxyType

from collections.abc import Mapping
# Mapping décrit une interface permettant notamment de consulter des valeurs associées à des clés,
# sans exiger que l'objet soit modifiable.

import math

from matplotlib.colors import is_color_like
# Cette fonction vérifie si une valeur peut être interprétée comme une couleur par Matplotlib.
# Expression	                    Résultat
# is_color_like("red")	            True
# is_color_like("#D4A017")	        True
# is_color_like("hotpink")	        True
# is_color_like("none")	            True
# is_color_like("#XYZ123")	        False
# is_color_like("prout")	        False
# Remarque que "none" est accepté. C'est important puisque nous l'utilisons pour glyph_bbox_edgecolor.

# @property                 Calculer dynamiquement une valeur
# field()                   Configurer un champ de dataclass
# default_factory           Fabriquer une valeur par défaut
# Mapping                   Décrire une interface de consultation
# MappingProxyType          Créer une vue en lecture seule
# __post_init__()           Compléter l'initialisation
# object.__setattr__()      Contourner ponctuellement frozen=True

def get_default_planets_colors() -> dict[str, str]:

    planets_colors = {
        "Soleil": "#D4A017",
        "Lune": "#708090",
        "Mercure": "#B8860B",
        "Vénus": "#389568",
        "Mars": "#C0392B",
        "Jupiter": "#4169E1",
        "Saturne": "#454545",
        "Uranus": "#0097A7",
        "Neptune": "#7952B3",
        "Pluton": "#800040"
    }

    return planets_colors


def get_default_aspects_colors() -> dict[str, str]:

    aspects_colors = {
        "Conjonction": "#7952B3",
        "Opposition": "#C0392B",
        "Carré": "#800040",
        "Trigone": "#4169E1",
        "Sextile": "#0097A7"
    }

    return aspects_colors




@dataclass(frozen=True, slots=True)
class ChartStyle:

    # *************************************************** Couleurs ***************************************************

    planets_colors: Mapping[str, str] = field(default_factory=get_default_planets_colors)
    aspects_colors: Mapping[str, str] = field(default_factory=get_default_aspects_colors)
    # ---------------------------------------------- field() ------------------------------------------------
    # @dataclass(frozen=True, slots=True)
    # class Example:    colors: dict[str, str] = field(default_factory=dict)

    # Décomposons cette instruction :
    # Élément	                    Rôle

    # colors	                    Nom du champ
    # dict[str, str]	            Annotation de type
    # field()	                    Configuration du champ
    # default_factory	            Fonction chargée de produire la valeur par défaut
    # dict	                        Fonction qui crée un dictionnaire vide
    # -------------------------------------------------------------------------------------------------------



    #====================================================== __post_init___ ================================================================
    def __post_init__(self) -> None:
        # -------------------------------------------------------- __post_init__() --------------------------------------------------------
        # La méthode __init__() permet d'initialiser une instance. Avec une dataclass, Python génère automatiquement cette méthode.
        # Mais nous pouvons également définir une méthode appelée __post_init__(),
        # que le constructeur généré exécutera automatiquement après l'initialisation des champs.

        # 1. Example() Création de l'instance

        # 2. __init__() Initialisation des champs
        #           self.name = "Aliss"

        # 3. __post_init__() Traitements supplémentaires
        #      => Instance prête à être utilisée

        # Cette méthode est notamment utile pour :
        # - Vérifier la validité des valeurs fournies.
        # - Effectuer des calculs supplémentaires.
        # - Normaliser certaines données.
        # - Protéger des objets mutables.
        # C'est ce dernier usage qui nous intéresse.

        # __post_init__() ne bénéficie d'aucun privilège particulier.
        # Les restrictions de frozen=True s'appliquent également à cette méthode.
        # Comment contourner cette restriction ?
        # Python nous fournit une méthode de bas niveau : object.__setattr__().
        # Sa syntaxe est la suivante : object.__setattr__(instance, nom_attribut, nouvelle_valeur)

        # Dans notre exemple :

        # @dataclass(frozen=True, slots=True)
        # class Example:
        #   name: str = "Aliss"
        # def __post_init__(self):
        #   object.__setattr__(self, "name", self.name.upper())

        # Argument	            Signification
        # self	                L'instance à modifier
        # "name"	            Le nom de l'attribut à modifier
        # self.name.upper()	    La nouvelle valeur à lui attribuer

        # Cette méthode contourne le mécanisme de protection installé par frozen=True.
        # C'est d'ailleurs celle qu'utilise le constructeur généré par une dataclass gelée pour initialiser ses champs.

        # @dataclass(frozen=True, slots=True)
        # class Example:
        #   name: str = "Aliss"
        # def __post_init__(self):
        #   object.__setattr__(self, "name", self.name.upper())

        # example = Example(name="Lulu")	                    Création de l'instance
        # object.__setattr__(self, "name", self.name.upper())	Modification autorisée par ce mécanisme de bas niveau
        # print(example.name)	                                Affichage de LULU
        # example.name = "Aliss"                                Modification interdite par frozen=True
        # ---------------------------------------------------------------------------------------------------------------------------------

        # Rayons        Finis, strictement positifs et ordonnés
        radii = (
            self.outer_radius,
            self.zodiac_inner_radius,
            self.graduation_inner_radius,
            self.houses_inner_radius,
            self.planet_radius,
            self.central_radius
        )

        for radius in radii:
            if not math.isfinite(radius):
                raise ValueError("Tous les rayons doivent être des nombres finis.")

        # if not all(math.isfinite(radius) for radius in radii):
        #   raise ValueError("Tous les rayons doivent être des nombres finis.")

        geometric_coherence = (
            self.outer_radius
            > self.zodiac_inner_radius
            > self.graduation_inner_radius
            > self.houses_inner_radius
            > self.planet_radius
            > self.central_radius > 0
        )

        if not geometric_coherence:
            raise ValueError(
                "La cohérence géométrique du dessin n'est pas respectée : "
                "les rayons doivent être strictement positifs et décroissants."
            )


        # Épaisseurs des lignes	        Finies, positives ou nulles
        linewidths = (
            self.outer_radius_linewidth,
            self.zodiac_inner_radius_linewidth,
            self.graduation_inner_radius_linewidth,
            self.houses_inner_radius_linewidth,
            self.central_radius_linewidth,
            self.zodiac_linewidth,
            self.house_linewidth,
            self.axis_cross_linewidth,
            self.aspect_linewidth,
            self.planet_marker_linewidth,
            self.graduation_linewidth,
            self.axis_cross_marker_linewidth
        )

        for linewidth in linewidths:
            if not math.isfinite(linewidth) or linewidth < 0:
                raise ValueError("L'épaisseur des lignes doit être finie, positive ou nulle.")


        # Tailles des polices	        Finies, strictement positives
        fontsizes = (
            self.planet_fontsize,
            self.zodiac_glyphs_fontsize,
            self.axis_cross_fontsize,
            self.house_number_fontsize
        )

        for fontsize in fontsizes:
            if not math.isfinite(fontsize) or fontsize <= 0:
                raise ValueError("La taille de la police doit être finie et strictement positive.")


        # Dimensions de la figure	    Finies, strictement positives
        if len(self.figure_size) != 2:
            raise ValueError("La surface de dessin doit avoir une longueur et une largeur.")

        for dimension in self.figure_size:
            if not math.isfinite(dimension) or dimension <= 0:
                raise ValueError("Les dimensions de la surface de dessin doivent être finies et strictement positives.")


        # Taille des marqueurs	        Finie, positive ou nulle
        if not math.isfinite(self.axis_cross_marker_size) or self.axis_cross_marker_size < 0:
            raise ValueError("La taille du repère des Angles doit être finie, positive ou nulle.")


        # Marge intérieure des bboxes	Finie, positive ou nulle
        if not math.isfinite(self.glyph_bbox_pad) or self.glyph_bbox_pad < 0:
            raise ValueError("La marge intérieure de l'arrière-plan des symboles doit être finie, positive ou nulle.")



        # Palettes de couleurs
        planets_colors_copy = get_default_planets_colors()
        for planet in self.planets_colors.keys():
            if planet not in planets_colors_copy.keys():
                raise ValueError(f"L'entrée '{planet}' n'est pas une planète valide.")

        aspects_colors_copy = get_default_aspects_colors()
        for aspect in self.aspects_colors.keys():
            if aspect not in aspects_colors_copy.keys():
                raise ValueError(f"L'entrée '{aspect}' n'est pas un aspect valide.")

        planets_colors_copy.update(self.planets_colors)
        aspects_colors_copy.update(self.aspects_colors)
        # Fusion des palettes avec update
        # La méthode update() modifie le dictionnaire sur lequel elle est appelée :
        # - Si la clé existe déjà, sa valeur est remplacée.
        # - Si la clé n'existe pas, elle est ajoutée.
        # - Les autres clés restent intactes.
        # # Nous construisons de nouveaux dictionnaires contenant les couleurs
        # par défaut, puis nous les actualisons avec les couleurs personnalisées.
        # Les dictionnaires obtenus sont indépendants des dictionnaires fournis.

        planets_protected_colors = MappingProxyType(planets_colors_copy)
        aspects_protected_colors = MappingProxyType(aspects_colors_copy)
        # ------------------------------------------------------ MappingProxyType ---------------------------------------------------------
        # Python fournit un outil permettant de créer une vue en lecture seule d'un dictionnaire.
        # Il appartient au module types :
        # from types import MappingProxyType

        # from types import MappingProxyTypecolors = {"Soleil": "gold", "Lune": "grey"}
        # protected_colors = MappingProxyType(colors)
        # print(protected_colors["Soleil"])

        # Pour empêcher les modifications accidentelles, nous pouvons créer le dictionnaire directement à l'intérieur de MappingProxyType :
        # protected_colors = MappingProxyType({    "Soleil": "gold",    "Lune": "grey"})
        # Dans cet exemple, nous ne conservons aucune variable donnant directement accès au dictionnaire original.
        # Comme les clés et les valeurs sont également immuables (ce sont des chaînes de caractères), notre palette est protégée
        # contre les modifications ordinaires.
        # ---------------------------------------------------------------------------------------------------------------------------------
        # MappingProxyType() empêche de modifier cette copie à travers la vue protégée.
        # frozen=True empêche de remplacer normalement le champ de notre dataclass.

        object.__setattr__(self, "planets_colors", planets_protected_colors)
        object.__setattr__(self, "aspects_colors", aspects_protected_colors)


        # Couleurs
        single_colors = (
            self.outer_radius_color,
            self.zodiac_inner_radius_color,
            self.graduation_inner_radius_color,
            self.houses_inner_radius_color,
            self.central_radius_color,
            self.graduation_color,
            self.house_line_color,
            self.axis_cross_linecolor,
            self.zodiac_line_color,
            self.house_number_fontcolor,
            self.zodiac_glyphs_fontcolor,
            self.axis_cross_fontcolor,
            self.axis_cross_marker_facecolor,
            self.axis_cross_marker_edgecolor,
            self.glyph_bbox_facecolor,
            self.glyph_bbox_edgecolor
        )

        for single_color in single_colors:
            if not is_color_like(single_color):
                raise ValueError(f"La couleur {single_color!r} doit être un code couleur valide.")
                # Le !r dans une f-string utilise la représentation repr() de la valeur. C'est particulièrement pratique
                # pour identifier les chaînes vides ou les espaces accidentels.

        for planet, planet_protected_color in planets_protected_colors.items():
            if not is_color_like(planet_protected_color):
                raise ValueError(f"La couleur {planet_protected_color!r} de {planet} doit être un code couleur valide.")

        for aspect, aspect_protected_color in aspects_protected_colors.items():
            if not is_color_like(aspect_protected_color):
                raise ValueError(f"La couleur {aspect_protected_color!r} de {aspect} doit être un code couleur valide.")

    #==================================================================================================================================

    outer_radius_color: str = "black"                   # Cercle extérieur du zodiaque
    zodiac_inner_radius_color: str = "black"            # Cercle intérieur du zodiaque
    graduation_inner_radius_color: str = "black"        # Cercle de graduation
    houses_inner_radius_color: str = "black"            # Cercle intérieur des numéros des maisons
    central_radius_color: str = "black"                 # Cercle central, le plus petit

    graduation_color: str = "black"
    house_line_color: str = "black"
    axis_cross_linecolor: str = "red"
    zodiac_line_color: str = "black"

    house_number_fontcolor: str = "black"
    zodiac_glyphs_fontcolor: str = "black"
    axis_cross_fontcolor: str = "red"

    # ********************************************** Taille de la figure ************************************************

    figure_size: tuple[float, float] = (10, 10)

    # ****************************************************** Rayons ******************************************************

    outer_radius: float = 1.0                   # Cercle extérieur du zodiaque
    zodiac_inner_radius: float = 0.75           # Cercle intérieur du zodiaque
    graduation_inner_radius: float = 0.70       # Cercle de graduation
    houses_inner_radius: float = 0.60           # Cercle intérieur des numéros des maisons
    planet_radius: float = 0.44                 # Glyphes planétaires
    central_radius: float = 0.25                # Cercle central, le plus petit

    @property
    def zodiac_radius(self) -> float:           # Glyphes zodiacaux
        return ((self.zodiac_inner_radius + self.outer_radius) / 2)

    @property
    def houses_numbers_radius(self) -> float:     # Numéros des maisons
        return ((self.houses_inner_radius + self.graduation_inner_radius) / 2)

    @property
    def axis_cross_label_radius(self) -> float:
        return self.outer_radius * 1.2

    @property
    def radial_limit(self) -> float:
        return self.outer_radius * 1.3

    # ------------------------------------------------ @property ---------------------------------------------------------------------
    # Ce décorateur permet de définir une méthode à laquelle on accède comme à un attribut.

    # Prenons un exemple indépendant d'ASTRO-LOGIK :

    # @dataclass(frozen=True, slots=True)
    # class Rectangle:
    #   width: float = 10.0
    #   height: float = 5.0

    # @property
    # def area(self) -> float:
    #   return self.width * self.height

    # Nous pouvons alors écrire :
    # rectangle = Rectangle()
    # print(rectangle.width)  # 10.0
    # print(rectangle.area)   # 50.0

    # Chaque modification des dimensions représente ici la création d'une nouvelle instance, puisque notre dataclass est frozen.
    # L'aire n'est pas stockée : elle est calculée chaque fois qu'on accède à la propriété.
    # Impossible, donc, d'avoir un rectangle de 10 × 5 qui prétend avoir une aire de 72.
    # -----------------------------------------------------------------------------------------------------------------------------------

    # ********************************************* Épaisseurs des lignes *********************************************

    outer_radius_linewidth: float = 1.2                 # épaisseur cercle extérieur du zodiaque
    central_radius_linewidth: float = 0.8               # épaisseur plus petit cercle
    zodiac_inner_radius_linewidth: float = 0.8          # épaisseur cercle intérieur du zodiaque
    houses_inner_radius_linewidth: float = 0.6           # épaisseur cercle intérieur des maisons
    graduation_inner_radius_linewidth: float = 0.6      # épaisseur cercle intérieur graduations


    axis_cross_linewidth: float = 1.0               # Axes ASC, DESC, IC, MC
    aspect_linewidth: float = 0.7                   # Aspects
    planet_marker_linewidth: float = 0.8            # 3 traits reliant les planètes au cercle graduations
    zodiac_linewidth: float = 1.5                   # Séparations zodiacales
    house_linewidth: float = 1.5                    # Cuspides des maisons

    graduation_linewidth: float = 0.4               # épaisseur des traits de graduations

    # *************************************************** Typographie ***************************************************

    # Glyphes planétaires
    planet_fontsize: float = 18

    # Glyphes zodiacaux
    zodiac_glyphs_fontsize: float = 24

    # Axes ASC, DESC, MC, IC
    # En astrologie, on regroupe ces quatre points sous le terme générique des Angles du thème (ou simplement les Angles).
    # On parle également parfois de la croix des angles.
    axis_cross_fontsize: float = 16
    axis_cross_fontfamily: str = "serif"
    axis_cross_fontstyle: str = "italic"
    axis_cross_fontweight: str = "bold"

    # Numéros maisons
    house_number_fontsize: float = 10
    house_number_fontfamily: str = "serif"

    # ********************************** Repères sur le cercle ASC, DESC, IC, MC ***************************************

    axis_cross_marker_shape: str = "o"
    axis_cross_marker_size: float = 30
    axis_cross_marker_facecolor: str = "white"
    axis_cross_marker_edgecolor: str = "red"
    axis_cross_marker_linewidth: float = 1

    # *************************************************** Graduations ***************************************************

    @property
    def graduation_length_30(self) -> float:
        return self.zodiac_inner_radius - self.graduation_inner_radius

    @property
    def graduation_length_10(self) -> float:
        return self.graduation_length_30 * 0.8

    @property
    def graduation_length_5(self) -> float:
        return self.graduation_length_30 * 0.6

    @property
    def graduation_length_1(self) -> float:
        return self.graduation_length_30 * 0.4

    # ******************************************** Marqueurs planétaires ********************************************

    @property
    def planet_arc_radius(self) -> float:
        return (self.houses_inner_radius + self.planet_radius)/2

    @property
    def planet_marker_end_radius(self) -> float:
        return (self.planet_arc_radius + self.planet_radius)/2

    # **************************************************** bboxes ****************************************************

    glyph_bbox_facecolor: str = "white"
    glyph_bbox_edgecolor: str = "none"
    glyph_bbox_pad: float = 0.5
    # Nous allons créer une propriété qui reconstruira le dictionnaire à partir de ces trois attributs.
    # Pourquoi procéder ainsi ?
    # Notre dataclass utilise frozen=True. Cependant, ce paramètre ne garantit pas l'immuabilité du contenu des objets mutables.
    # Par exemple, si notre dataclass contenait directement un dictionnaire,
    # frozen=True empêcherait de remplacer ce dictionnaire, mais pas de modifier ses éléments.
    # En construisant un nouveau dictionnaire à chaque accès à la propriété, nous évitons ce problème.

    @property
    def glyph_bbox(self) -> dict[str, str | float]:
        return {
            "facecolor": self.glyph_bbox_facecolor,
            "edgecolor": self.glyph_bbox_edgecolor,
            "pad": self.glyph_bbox_pad
            }