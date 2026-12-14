import math

# =============================================== CALCUL ASCENDANT, DESCENDANT ===============================================

def get_ascendant_and_descendant(
    local_sidereal_angle: float,
    latitude: float,
    mean_obliquity: float
) -> tuple[float, float]:

    """
    Calcule les longitudes écliptiques de l'Ascendant (ASC)
    et du Descendant (DSC).

    x = - (sin θ * cos ε + tan φ * sin ε)
    \ny = cos θ
    \nASC = atan2(y, x)

    - ε : obliquité de l'écliptique (mean_obliquity)
    - θ : angle sidéral local (local_sidereal_angle)
    - φ : latitude géographique (latitude)

    Args:
        local_sidereal_angle (float): Angle sidéral local en radians.
        latitude (float): Latitude géographique en degrés.
        mean_obliquity (float): Obliquité moyenne de l'écliptique en degrés.

    Returns:
        tuple[float, float]: Longitudes écliptiques de l'Ascendant
            et du Descendant en degrés, dans cet ordre.

    Raises:
        ValueError: 
            - Latitude hors du domaine géographique autorisé.
            - Latitude correspondant à un pôle géographique.
            - Coïncidence exacte ou numérique des plans de l'écliptique et de l'horizon.
            - Impossibilité de distinguer les intersections orientale et occidentale.

    Notes:
        Les calculs trigonométriques sont effectués en radians.
        Le Descendant est situé à 180° de l'Ascendant.
        Les longitudes retournées sont normalisées dans [0°, 360°[.
        L'Ascendant correspond à l'intersection de l'écliptique avec l'horizon oriental.
        Le Descendant correspond à l'intersection de l'écliptique avec l'horizon occidental.
    """

    if latitude < -90 or latitude > 90:
        raise ValueError(
            "La latitude est hors du domaine géographique autorisé."
        )

    if abs(latitude) == 90:
        raise ValueError(
            "Une latitude de valeur absolue 90° ne permet pas de définir un ascendant."
        )
    
    latitude_rad = math.radians(latitude)
    obliquity_rad = math.radians(mean_obliquity)

    x = -(math.sin(local_sidereal_angle) * math.cos(obliquity_rad) + math.tan(latitude_rad) * math.sin(obliquity_rad))

    y = math.cos(local_sidereal_angle)


    # RÉCAPITULATIF
    # Nous avons désormais trois mécanismes de protection :
    # 
    # Situation	                                                Comportement
    # x et y proches de zéro	                                Exception : singularité géométrique
    # Angle horaire proche de 0° ou ±180°	                    Exception : distinction est/ouest impossible
    # Angle horaire strictement positif, hors cas limites	    Correction de la longitude de 180°
    # Angle horaire strictement négatif, hors cas limites	    Conservation de la longitude


    # SINGULARITÉ GÉOMÉTRIQUE
    
    # Lorsque x et y sont simultanément nuls, les plans de l'écliptique et de l'horizon coïncident.
    # Il n'existe alors plus de couple unique de points d'intersection permettant de déterminer l'ASC et le DSC.

    # Cette vérification doit précéder atan2(), car Python retourne une valeur même lorsque la direction du vecteur (0, 0) 
    # est mathématiquement indéterminée.

    if math.isclose(y, 0, rel_tol=0.0, abs_tol=1e-9) and math.isclose(x, 0, rel_tol=0.0, abs_tol=1e-9):
        raise ValueError("Les plans de l'écliptique et de l'horizon coïncident "
        "ou sont numériquement indiscernables. "
        "Impossible de déterminer l'ascendant et le descendant.")
    
    ascendant_ecliptic_longitude = math.degrees(math.atan2(y, x)) % 360

    right_ascension = get_right_ascension(ascendant_ecliptic_longitude, mean_obliquity)
    hour_angle = get_hour_angle(local_sidereal_angle, right_ascension)


    # DISTINCTION EST/OUEST IMPOSSIBLE

    # Lorsque l'angle horaire vaut 0° ou ±180°, le point se trouve sur le méridien local.
    # Il n'appartient ni au côté oriental ni au côté occidental.
    #
    # Pour un point situé sur l'horizon, cette situation correspond à un cas de tangence du mouvement diurne
    # avec l'horizon, hors singularité des pôles géographiques.
    #
    # Il est donc impossible de distinguer l'ASC du DSC selon le critère du lever et du coucher.

    if (
        math.isclose(hour_angle, 0, rel_tol=0.0, abs_tol=1e-9) 
        or math.isclose(abs(hour_angle), 180, rel_tol=0.0, abs_tol=1e-9)
        ):
            raise ValueError(
                "Impossible de distinguer l'ascendant du descendant : "
                "les points d'intersection avec l'horizon sont situés sur le méridien local."
            )
    
    # INVERSION EST/OUEST

    # L'ascendant est défini comme le point de l'écliptique qui se lève à l'horizon oriental.

    # La formule utilisant atan2() fournit un candidat, mais ne garantit pas qu'il s'agit du point oriental.

    # Les deux intersections sont diamétralement opposées et leurs hauteurs sont nulles, aux erreurs numériques près.

    # Nous calculons l'ascension droite du candidat, puis son angle horaire pour identifier sa position :
    # - Angle horaire négatif : côté oriental (ASC).
    # - Angle horaire positif : côté occidental (DSC).
    #
    # Les cas limites sur le méridien ont été exclus auparavant.
    #
    # Si le candidat appartient au côté occidental, une rotation de 180° permet d'obtenir l'ascendant.

    if hour_angle > 0:
        ascendant_ecliptic_longitude = (ascendant_ecliptic_longitude + 180) % 360

    descendant_ecliptic_longitude = (ascendant_ecliptic_longitude + 180) % 360

    return ascendant_ecliptic_longitude, descendant_ecliptic_longitude

# =============================================== CALCUL IC et MC ===============================================

def get_medium_coeli_and_imum_coeli(local_sidereal_angle, mean_obliquity):

    obliquity_rad = math.radians(mean_obliquity)

    formula_ecliptic_longitude_medium_coeli = math.atan2(
        math.sin(local_sidereal_angle)/math.cos(obliquity_rad), 
        math.cos(local_sidereal_angle)
        )
    
    medium_coeli = math.degrees(formula_ecliptic_longitude_medium_coeli) % 360

    imum_coeli = (medium_coeli + 180) % 360

    return medium_coeli, imum_coeli

# =============================================== CALCUL DECLINAISON ===============================================

def get_declination(ecliptic_longitude: float, mean_obliquity: float) -> float:
    """
    Calcule la déclinaison d'un point situé sur l'écliptique.

    δ = arcsin(sin(ε) * sin(λ))

    - ε (obliquité) : mean_obliquity
    - λ (longitude écliptique) : ecliptic_longitude
    - δ (déclinaison) : declination

    Args:
        ecliptic_longitude (float): Longitude écliptique en degrés.
        mean_obliquity (float): Obliquité moyenne en degrés.

    Returns:
        float: Déclinaison en degrés, comprise entre -90 et +90.

    Notes:
        Les calculs intermédiaires sont effectués en radians.
        La latitude écliptique du point est supposée nulle.
        La déclinaison peut être négative.
    """

    ecliptic_longitude_rad = math.radians(ecliptic_longitude)
    mean_obliquity_rad = math.radians(mean_obliquity)

    declination_rad = math.asin(math.sin(mean_obliquity_rad) * math.sin(ecliptic_longitude_rad))
    # Attention : contrairement aux longitudes écliptiques, la déclinaison peut être négative. 
    # Il ne faudra donc surtout pas appliquer de % 360 à notre résultat.

    declination = math.degrees(declination_rad)

    return declination

# =============================================== CALCUL pour la domification PLACIDUS ===============================================

def get_right_ascension(ecliptic_longitude: float, mean_obliquity: float) -> float:

    """Calcule l'ascension droite d'un point situé sur l'écliptique.

    α = atan2(sin(λ) * cos(ε), cos(λ))

    - α : ascension droite
    - λ : longitude écliptique
    - ε : obliquité de l'écliptique

    Args:
        ecliptic_longitude (float): Longitude écliptique en degrés.
        mean_obliquity (float): Obliquité moyenne en degrés.

    Returns:
        float: Ascension droite en degrés, dans l'intervalle [0, 360[.

    Notes:
        La formule suppose une latitude écliptique nulle.
        Les calculs trigonométriques sont effectués en radians.
        Le modulo 360 est appliqué après la conversion en degrés.
    """

    ecliptic_longitude_rad = math.radians(ecliptic_longitude)
    mean_obliquity_rad = math.radians(mean_obliquity)

    right_ascension_rad = math.atan2(math.sin(ecliptic_longitude_rad) * math.cos(mean_obliquity_rad), math.cos(ecliptic_longitude_rad))
    right_ascension = math.degrees(right_ascension_rad) % 360

    return right_ascension


def get_diurnal_semi_arc(latitude: float, declination: float) -> float:

    """Calcule le semi-arc diurne.

    H₀ = arccos(-tan(φ) * tan(δ))

    - H₀ : semi-arc diurne
    - φ : latitude géographique
    - δ : déclinaison

    Args:
        latitude (float): Latitude géographique en degrés.
        declination (float): Déclinaison en degrés.

    Returns:
        float: Semi-arc diurne en degrés, compris entre 0 et 180.

    Raises:
        ValueError: Si le point ne se lève pas ou ne se couche
            pas, hors tolérance numérique.

    Notes:
        Les angles sont convertis en radians pour les calculs
        trigonométriques.
        Les dépassements des bornes de l'arccosinus inférieurs
        ou égaux à la tolérance absolue de 1e-12 sont corrigés.
        Les valeurs 0° et 180° correspondent à des cas limites.
    """

    latitude_rad = math.radians(latitude)
    declination_rad = math.radians(declination)

    argument = -math.tan(latitude_rad) * math.tan(declination_rad)

    if argument > 1 and math.isclose(argument, 1, rel_tol=0, abs_tol=1e-12):
        argument = 1
    if argument < -1 and math.isclose(argument, -1, rel_tol=0, abs_tol=1e-12):
        argument = -1

    if not -1 <= argument <= 1:
        raise ValueError("Semi-arc diurne non défini : le point ne se lève pas ou ne se couche pas.")

    diurnal_semi_arc_rad = math.acos(argument)
    diurnal_semi_arc = math.degrees(diurnal_semi_arc_rad)
    return diurnal_semi_arc


# math.acos() : l'arccosinus.
# L'arccosinus, comme l'arcsinus, n'accepte que des valeurs comprises entre −1 et +1.
# Expression	Résultat
# arccos(−1)	180°
# arccos(−0,5)	120°
# arccos(0)	    90°
# arccos(0,5)	60°
# arccos(1)	    0°
# arccos(1,5)	Impossible
# Et c'est précisément ici que se cache l'une des grandes limitations géographiques de Placidus.
# Aux latitudes élevées, certains points de l'écliptique peuvent ne jamais se lever ou ne jamais se coucher. 
# Notre expression peut alors sortir de l'intervalle autorisé.

# Dans notre fonction, nous allons donc décomposer la formule en deux étapes.
# Étape 1 : calculer l'argument de l'arccosinus.
# Étape 2 : vérifier sa validité avant de calculer le semi-arc diurne.

# Trois situations peuvent se présenter :
# Valeur de A	Conséquence astronomique
# A inférieur à −1	Le point reste au-dessus de l'horizon.
# A compris entre −1 et +1	Le calcul est mathématiquement possible.
# A supérieur à +1	Le point reste sous l'horizon.
# Les valeurs exactement égales à −1 ou +1 correspondent à des cas limites où le point effleure l'horizon.
# Dans ASTROLOGIK, nous devrons donc intercepter les valeurs hors domaine pour éviter que le calcul de Placidus ne fasse planter tout le programme.


def get_nocturnal_semi_arc(diurnal_semi_arc) -> float:

    """Calcule le semi-arc nocturne.

    Hₙ = 180° - H₀

    - H₀ : semi-arc diurne
    - Hₙ : semi-arc nocturne

    Args:
        Semi-arc diurne (float) : en degrés , compris entre 0 et 180.

    Returns:
        float: Semi-arc nocturne en degrés, compris entre 0 et 180.

    Raises:
        ValueError: Si le semi-arc diurne n'est pas défini.

    Notes:
        Réutilise get_diurnal_semi_arc() pour calculer H₀.
    """

    # Situation 	             Semi-arc diurne	     Semi-arc nocturne
    # Équinoxe	                     90°	                90°
    # Journée longue	             110°	                70°
    # Journée courte	             70°	                110°
    # Cas limite jour polaire	     180°	                0°
    # Cas limite nuit polaire	     0°	                    180°

    nocturnal_semi_arc = 180 - diurnal_semi_arc
    return nocturnal_semi_arc


def get_hour_angle(local_sidereal_angle: float, right_ascension: float) -> float:

    """Calcule l'angle horaire d'un point céleste.

    H = θ - α

    - H : angle horaire
    - θ : angle sidéral local
    - α : ascension droite

    Args:
        local_sidereal_angle (float): Angle sidéral local en radians.
        right_ascension (float): Ascension droite en degrés.

    Returns:
        float: Angle horaire en degrés, dans l'intervalle [-180, 180[.
        Permet de distinguer facilement les deux côtés du méridien lors du calcul des cuspides.

    Notes:
        L'angle horaire indique la position de l'astre par rapport au méridien.
        Un angle négatif indique une position à l'est du méridien.
        Un angle positif indique une position à l'ouest du méridien.
        Un angle nul correspond à la culmination supérieure.
        Un angle de -180° correspond à la culmination inférieure.
    """

    local_sidereal_angle_deg = math.degrees(local_sidereal_angle)

    raw_hour_angle = local_sidereal_angle_deg - right_ascension

    hour_angle_180 = (raw_hour_angle + 180) % 360

    hour_angle = hour_angle_180 - 180

    return hour_angle

# angle % 360 : Cette opération ramène nos angles dans l'intervalle [0°, 360°[.
# Mais désormais, nous voulons travailler dans l'intervalle [−180°, 180°[.
# Pour y parvenir, nous allons procéder en trois étapes :
# 1. Ajouter 180° à notre angle.
# 2. Appliquer le modulo 360.
# 3. Soustraire 180°.

# Angle initial	     +180	        Modulo 360	     − 180
# 30°	              210°	            210°	       30°
# −30°	              150°	            150°	      −30°
# −340°	             −160°	            200°	       20°
# 340°	              520°	            160°	      −20°
# 180°	              360°	            0°	          −180°


def get_altitude(
    latitude: float,
    declination: float,
    hour_angle: float
) -> float:

# Formule : h = arcsin(sinφ * sinδ + cosφ * cosδ * cosH)

# Symbole	 Signification	            Variable Python
# h          hauteur                    altitude
# φ          latitude géographique      latitude
# δ          déclinaison                declination
# H          angle horaire              hour_angle

    hour_angle_radians = math.radians(hour_angle)
    declination_radians = math.radians(declination)
    latitude_radians = math.radians(latitude)

    sin_altitude = (
        math.sin(latitude_radians) * math.sin(declination_radians)
        + math.cos(latitude_radians) * math.cos(declination_radians)
        * math.cos(hour_angle_radians)
    )

    # Corrige les éventuels dépassements de l'intervalle [-1, 1] dus aux imprécisions des calculs en virgule flottante.
    sin_altitude = min(1.0, max(-1.0, sin_altitude))

    altitude_rad = math.asin(sin_altitude)
    altitude = math.degrees(altitude_rad)
    return altitude