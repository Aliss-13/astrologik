from astronomy.coordinates import get_hour_angle, get_diurnal_semi_arc, get_right_ascension, get_declination

# ======================================================= MAISONS EGALES ============================================================
def get_equal_houses(ascendant):

    houses = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]

    houses_longitudes = []
    for house_number in houses:
        house_longitude = (ascendant + (house_number-1)*30) % 360
        houses_longitudes.append(house_longitude)

    return houses_longitudes

# ======================================================= PORPHYRE ============================================================
def get_porphyre_houses(ascendant, ic, descendant, mc):

    quadrants = [
    (ascendant, ic),
    (ic, descendant),
    (descendant, mc),
    (mc, ascendant)
    ]

    houses_longitudes_porphyre = []

    for start, end in quadrants:
        arc = (end - start) % 360
        step = arc / 3
            
        for i in range(0, 3):
            longitude = (start + i*step) %360
            houses_longitudes_porphyre.append(longitude)

    return houses_longitudes_porphyre


# ======================================================= PLACIDUS ============================================================
def get_placidus_11th_cusp_residual(
    ecliptic_longitude: float,
    local_sidereal_angle: float,
    latitude: float,
    mean_obliquity: float
) -> float:

    # Contrairement à Porphyre, Placidus ne divise pas directement la distance zodiacale entre le MC et l'ASC en trois parties égales.
    # Il repose sur la division du temps de parcours apparent des points célestes.
    # Pour un point situé sur la cuspide XI :
    # - Il se trouve à l'est du méridien.
    # - Il est au-dessus de l'horizon.
    # - Il lui reste un tiers de son propre semi-arc diurne à parcourir avant sa culmination supérieure.

    # L'équation de la cuspide XI : H = -H₀/3
    #  - H : angle horaire
    #  - H₀ : semi-arc diurne

    # Résidu : f(λ) = H(λ) + H₀(λ)/3

    right_ascension = get_right_ascension(ecliptic_longitude, mean_obliquity)
    declination = get_declination(ecliptic_longitude, mean_obliquity)
    diurnal_semi_arc = get_diurnal_semi_arc(latitude, declination)
    hour_angle = get_hour_angle(local_sidereal_angle, right_ascension)

    placidus_11th_cusp_residual = hour_angle + diurnal_semi_arc/3

    return placidus_11th_cusp_residual


def get_placidus_11th_cusp(ascendant : float, mc : float, local_sidereal_angle : float, latitude : float, 
                           mean_obliquity : float, max_iterations : int=100) -> float:

    # La limite astronomique, qui sera à placer dans la future fonction get_placidus_houses
    # Le système Placidus classique présente des problèmes au niveau des cercles polaires et au-delà, car certains points de l'écliptique ne 
    # se lèvent plus ou ne se couchent plus.
    # La latitude critique se calcule ainsi : φ_critique = 90° - ε
    # Avec :
    # - φ : latitude géographique
    # - ε : obliquité de l'écliptique

    if abs(latitude) >= (90 - mean_obliquity):
        raise ValueError("Le système Placidus n'est pas défini aux latitudes polaires.")

    # m représente la longitude écliptique, c'est elle qu'on cherche pour que la formule Résidu : f(λ) = H(λ) + H₀(λ)/3 fasse 0
    # fm est le résidu associé à cette longitude

    # ======================== # Initialisation des bornes de l'intervalle à réduire : entre le MC et l'ascendant
    a = mc
    b = ascendant

    # ======================== # Déroulement angulaire en cas de franchissement de 0°. Permet de conserver un intervalle croissant (a < b).
    if b < a:
        a -= 360

    # ======================== # Calcul des résidus du MC et de l'ascendant (bornes initiales)
    fa = get_placidus_11th_cusp_residual(a, local_sidereal_angle, latitude, mean_obliquity)   # Résidu de la borne inférieure
    # fm : résidu du milieu qui sera calculé dans la boucle
    fb = get_placidus_11th_cusp_residual(b, local_sidereal_angle, latitude, mean_obliquity)   # Résidu de la borne supérieure

    # ======================== # Vérification des conditions initiales :
    # - Une des bornes est déjà une racine.
    # - Les résidus ne présentent pas de changement de signe.
    if fa == 0:
        return a % 360
    if fb == 0:
        return b % 360
    if fa * fb > 0:
        raise ValueError ("L'intervalle initial n'encadre pas une racine.")
    
    # ======================== # Boucle qui va réduire progressivement l'intervalle
    # Attention à la mise à jour des variables
    # Pour notre prochaine itération, nous aurons besoin de deux informations :
    # - La longitude de chaque borne (a et b).
    # - Le résidu associé à chaque borne (fa et fb).
    # Or, en écrivant b = m, nous modifions la longitude de la borne supérieure, mais son résidu fb correspond toujours à l'ancienne longitude !
    # Il faut donc également mettre à jour ce résidu.

    tolerance = 1e-6
    iterations = 0

    while b - a > tolerance and iterations < max_iterations:
    # b - a : largeur de l'intervalle, m est le milieu de l'intervalle
    # Tant que la largeur de l'intervalle dépasse la tolérance,
    # calculer son milieu et le résidu correspondant.
        iterations += 1
        m = (a + b) / 2
        fm = get_placidus_11th_cusp_residual(m, local_sidereal_angle, latitude, mean_obliquity)

        # Le résidu est nul : la racine (longitude correspondant au résidu nul) est trouvée.
        if fm == 0:
            return m % 360

        # Le changement de signe se situe entre a et m : déplacement de la borne supérieure.
        elif fa * fm < 0:
            b = m
            fb = fm
            
        # Le changement de signe se situe entre m et b : déplacement de la borne inférieure.
        else:
            a = m
            fa = fm

    # Si la boucle n'a pas retourné d'intervalle assez précis
    if b - a > tolerance:
        raise RuntimeError("La dichotomie n'a pas convergé.")
    
    m = (a + b)/2
    # À la sortie de la boucle, a et b possèdent bien leurs dernières valeurs.
    # En revanche, m correspond encore au milieu calculé avant la dernière modification des bornes.
    # m = (a + b)/2 permet de recalculer m avec les dernières valeurs de a et b.
    return m % 360



# ==================== Placement des planètes dans les maisons indépendamment de la méthode de calcul ================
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
def get_houses_longitudes(ascendant, ic, descendant, mc, choice=None):

    houses_longitudes = None

    if choice == "1":
        print("PLACIDUS : en construction")
        
    elif choice == "2":
        houses_longitudes = get_equal_houses(ascendant)

    elif choice == "3":
        houses_longitudes = get_porphyre_houses(ascendant, ic, descendant, mc)

    elif choice == "4":
        print("SIGNES ENTIERS : en construction")

    return houses_longitudes



        