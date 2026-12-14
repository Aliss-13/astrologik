from astronomy.coordinates import get_hour_angle, get_diurnal_semi_arc, get_right_ascension, get_declination
from numerical.solvers import bisection
import math

# ======================================================= MAISONS EGALES ============================================================
def get_equal_houses(ascendant):

    houses = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]

    houses_longitudes = []
    for house_number in houses:
        house_longitude = (ascendant + (house_number-1)*30) % 360
        houses_longitudes.append(house_longitude)

    return tuple(houses_longitudes)

# ======================================================= SIGNES ENTIERS ============================================================
def get_whole_sign_houses(ascendant):
    first_cusp = ascendant - (ascendant % 30)
    return get_equal_houses(first_cusp)

# ======================================================= PORPHYRE ============================================================
def get_porphyre_houses(ascendant, ic, descendant, mc):

    quadrants = [
    (ascendant, ic),
    (ic, descendant),
    (descendant, mc),
    (mc, ascendant)
    ]

    houses_longitudes_porphyre = []
    
    arcs = []

    for start, end in quadrants:
        arc = (end - start) % 360
        arcs.append(arc)

    # arcs = [(end - start) % 360 for start, end in quadrants]

    total_arcs = sum(arcs)

    if not math.isclose(total_arcs, 360, rel_tol=0.0, abs_tol=1e-9):
        raise ValueError("Les arcs ne sont pas valides : calcul des longitudes des maisons impossible.")

    for arc in arcs:
        if math.isclose(arc, 0, rel_tol=0.0, abs_tol=1e-9):
            raise ValueError("Présence d'un arc de valeur nulle : calcul des longitudes des maisons impossible.")


    for quadrant, arc in zip(quadrants, arcs):
        start, end = quadrant
        step = arc / 3
                
        for i in range(0, 3):
            longitude = (start + i*step) %360
            houses_longitudes_porphyre.append(longitude)

    return tuple(houses_longitudes_porphyre)   

# ======================================================= PLACIDUS ============================================================
def get_placidus_nth_cusp_residual(
    ecliptic_longitude: float,
    local_sidereal_angle: float,
    latitude: float,
    mean_obliquity: float,
    semi_arc_factor: int
) -> float:
    # Unités :
    # - local_sidereal_angle : radians.
    # - Longitudes, latitude et obliquité : degrés.

# Contrairement à Porphyre, Placidus ne divise pas directement la distance zodiacale entre le MC et l'ASC en trois parties égales.
# Il repose sur la division du temps de parcours apparent des points célestes.
# Pour un point situé sur la cuspide XI :
# - Il se trouve à l'est du méridien.
# - Il est au-dessus de l'horizon.
# - Il lui reste un tiers de son propre semi-arc diurne à parcourir avant sa culmination supérieure.

# L'équation de la cuspide XI : H = -H₀/3
#  - H : angle horaire
#  - H₀ : semi-arc diurne

# Équation générale : H = -nH₀/3
# Résidu : f(λ) = H(λ) + nH₀(λ)/3
#
# Coefficients du semi-arc diurne :
# XI   : n =  1
# XII  : n =  2
# IX   : n = -1
# VIII : n = -2

    coefficients = (-2, -1, 1, 2)

    if type(semi_arc_factor) is not int:
        raise TypeError("Le facteur du semi-arc doit être un entier.")
    
    if semi_arc_factor not in coefficients:
        raise ValueError("Le facteur du semi-arc doit être égal à -2, -1, 1 ou 2.")
    
    right_ascension = get_right_ascension(ecliptic_longitude, mean_obliquity)
    declination = get_declination(ecliptic_longitude, mean_obliquity)
    diurnal_semi_arc = get_diurnal_semi_arc(latitude, declination)
    hour_angle = get_hour_angle(local_sidereal_angle, right_ascension)

    placidus_nth_cusp_residual = hour_angle + semi_arc_factor * diurnal_semi_arc/3

    return placidus_nth_cusp_residual


def get_placidus_nth_cusp(
    start: float, 
    end: float, 
    local_sidereal_angle: float, 
    latitude: float, 
    mean_obliquity: float, 
    semi_arc_factor: int, 
    max_iterations: int = 100
    ) -> float:
    # Unités :
    # - local_sidereal_angle : radians.
    # - latitude et obliquité : degrés.
    
    # Limite astronomique
    # Le système Placidus classique présente des problèmes au niveau des cercles polaires et au-delà, car certains points de l'écliptique ne 
    # se lèvent plus ou ne se couchent plus.
    
    # La latitude critique se calcule ainsi : φ_critique = 90° - ε
    # Avec :
    # - φ : latitude géographique
    # - ε : obliquité de l'écliptique
    #
    # La valeur absolue de la latitude permet de prendre en compte les deux hémisphères.

    if abs(latitude) >= (90 - mean_obliquity):
        raise ValueError("Le système Placidus n'est pas défini aux latitudes polaires.")
    
    # ======================== # Initialisation des bornes de l'intervalle de recherche à réduire :
    # - MC → ASC pour les cuspides XI et XII.
    # - DSC → MC pour les cuspides VIII et IX.
    # Les bornes doivent correspondre au quadrant astronomique approprié.
    
    a = start
    b = end

    # La dichotomie recherche la longitude écliptique λ pour laquelle le résidu suivant s'annule :
    # f(λ) = H(λ) + nH₀(λ)/3

    # Dans la fonction bisection :
    # - m représente le milieu de l'intervalle [a, b], soit une longitude écliptique candidate.
    # - fm représente le résidu associé à cette longitude.

    # La dichotomie suppose que le résidu est continu sur l'intervalle.
    # Un mauvais choix des bornes peut entraîner une convergence vers une discontinuité de l'angle horaire plutôt que vers une racine.

    # ======================== # Déroulement angulaire en cas de franchissement de 0°. Permet de conserver un intervalle croissant (a < b).
    # Exemple : [300°, 30°] devient [-60°, 30°].

    if b < a:
        a -= 360

    def residual_calculator(ecliptic_longitude: float) -> float:
        # La closure capture les paramètres astronomiques et le coefficient du semi-arc afin de fournir à bisection une 
        # fonction résiduelle ne dépendant que d'une seule variable : la longitude écliptique λ.
        return get_placidus_nth_cusp_residual(ecliptic_longitude, local_sidereal_angle, latitude, mean_obliquity, semi_arc_factor)
    cusp_longitude = bisection(residual_calculator, a, b, max_iterations)
    # Normalisation de la longitude obtenue dans l'intervalle [0°, 360°[.
    return cusp_longitude % 360
    
    
def get_placidus_houses(
        ascendant: float, 
        ic: float, 
        descendant: float, 
        mc: float, 
        local_sidereal_angle: float, 
        latitude: float, 
        mean_obliquity: float, 
        max_iterations: int = 100
        ) -> tuple[float, ...]:

    viiith_cusp = get_placidus_nth_cusp(descendant, mc, local_sidereal_angle, latitude, mean_obliquity, -2, max_iterations) 
    ixth_cusp = get_placidus_nth_cusp(descendant, mc, local_sidereal_angle, latitude, mean_obliquity, -1, max_iterations)
    xith_cusp = get_placidus_nth_cusp(mc, ascendant, local_sidereal_angle, latitude, mean_obliquity, 1, max_iterations)
    xiith_cusp = get_placidus_nth_cusp(mc, ascendant, local_sidereal_angle, latitude, mean_obliquity, 2, max_iterations)

    vith_cusp = (xiith_cusp + 180) % 360
    vth_cusp = (xith_cusp + 180) % 360
    iiith_cusp = (ixth_cusp + 180) % 360
    iith_cusp = (viiith_cusp + 180) % 360

    houses_longitudes_placidus = (
        ascendant, 
        iith_cusp, 
        iiith_cusp, 
        ic, 
        vth_cusp, 
        vith_cusp, 
        descendant,
        viiith_cusp, 
        ixth_cusp, 
        mc, 
        xith_cusp, 
        xiith_cusp
    )
    
    return houses_longitudes_placidus

# ==================== PLACEMENT DES PLANETES DANS LES MAISONS indépendamment de la méthode de calcul ================
def get_planet_position_in_house(houses, longitudes):

    planets_in_houses = {}

    for i in range (0, 12):
        house_number = i + 1
        end = houses[(i + 1) % 12]
        start = houses[i]

        for name, longitude in longitudes.items():

            in_house = False

            if start < end:
                if start <= longitude < end:
                    in_house = True

            if start > end:
                if start <= longitude < 360 or 0 <= longitude < end:
                    in_house = True
                    
            if in_house:
                planets_in_houses[name] = house_number

    return planets_in_houses

# ==================== Récupération des longitudes des maisons en fonction de la méthode de calcul choisie ================
def get_houses_longitudes(
        ascendant, 
        ic, 
        descendant, 
        mc, 
        local_sidereal_angle, 
        latitude, 
        mean_obliquity,
        max_iterations=100,
        choice=None):

    houses_longitudes = None

    if choice == "1":
        houses_longitudes = get_placidus_houses(
            ascendant, 
            ic, 
            descendant, 
            mc, 
            local_sidereal_angle, 
            latitude, 
            mean_obliquity,
            max_iterations)
        
    elif choice == "2":
        houses_longitudes = get_equal_houses(ascendant)

    elif choice == "3":
        houses_longitudes = get_porphyre_houses(ascendant, ic, descendant, mc)

    elif choice == "4":
        houses_longitudes = get_whole_sign_houses(ascendant)

    return houses_longitudes