from collections.abc import Callable
import math

# fonction d'ordre supérieur (higher-order function) : 
# fonction qui reçoit une autre fonction en argument ou qui renvoie une fonction.
# En Python, une fonction peut être transmise en argument à une autre fonction, comme un entier, une chaîne ou une liste.

def bisection(
        function: Callable[[float], float], 
        a: float, 
        b: float, 
        max_iterations: int = 100, 
        tolerance: float = 1e-6) -> float:
    """
    Recherche une racine d'une fonction continue par la méthode de dichotomie:
        - Méthode: réduction successive d'un intervalle en le divisant en deux.
        - Préconditions: fonction continue sur l'intervalle et résidus aux bornes de signes opposés, sauf si une borne est déjà une racine.
        - Condition d'arrêt: racine exacte trouvée /ou largeur de l'intervalle inférieure ou égale à la tolérance.
        - Limites: La méthode ne garantit pas la détection de toutes les racines d'une fonction et présente certaines limites liées aux nombres flottants.

    Args:
        function (Callable[[float], float]): fonction résiduelle continue dont on recherche une racine.
        a (float): borne inférieure de l'intervalle initial.
        b (float): borne supérieure de l'intervalle initial.
        max_iterations (int): nombre maximal d'itérations. Par défaut : 100.
        tolerance (float): largeur maximale de l'intervalle final autorisée pour considérer la convergence comme atteinte. Par défaut : 1e-6.

    Returns:
        float: racine exacte ou approximation d'une racine de la fonction sur l'intervalle initial.

    Raises:

        ValueError:
            - Bornes, tolérance ou résidus non finis.
            - Bornes inversées.
            - Tolérance non strictement positive.
            - Nombre maximal d'itérations non strictement positif.
            - Résidus aux bornes de même signe strict.

        TypeError: max_iterations n'est pas de type int.
        
        RuntimeError: absence de convergence dans le nombre maximal d'itérations autorisé.

    Notes:
        - Détection des racines: la méthode ne détecte pas nécessairement toutes les racines.
        - Précision: la tolérance concerne la largeur de l'intervalle, pas le résidu.
        - Underflow: les signes sont comparés directement pour éviter les erreurs liées à leur multiplication.
        - Limites numériques: la représentation des nombres flottants peut limiter la précision ou empêcher la convergence.
        - Précision théorique: |m − xᵣ| ≤ tolerance / 2

    Exemples:
        Recherche d'une racine de f(x) = x² − 25 :

        >>> def residual(x):
        ...     return x ** 2 - 25
        >>> bisection(residual, 0, 10)
        5.0

    """
    if not all(math.isfinite(number) for number in (a, b, tolerance)):
        raise ValueError("Les bornes et la tolérance doivent être des nombres finis.")

    if a > b:
        raise ValueError("Les bornes sont inversées.")

    if tolerance <= 0:
        raise ValueError("La tolérance doit être strictement positive.")
    
    if type(max_iterations) is not int:
        raise TypeError("Le maximum d'itérations doit être un entier.")

    if max_iterations <= 0:
        raise ValueError("Le maximum d'itérations doit être strictement positif.")

    
    fa = function(a)
    fb = function(b)

    if not all(math.isfinite(number) for number in (fa, fb)):
        raise ValueError("Les résidus fa et fb doivent être des nombres finis.")

    if fa == 0:
        return a
    if fb == 0:
        return b

    if (fa > 0 and fb > 0) or (fa < 0 and fb < 0):
        raise ValueError("L'intervalle initial n'encadre pas une racine.")

    iterations = 0

    while b - a > tolerance and iterations < max_iterations:
        iterations += 1
        m = (a + b) / 2
        fm = function(m)
        if not math.isfinite(fm):
            raise ValueError("Le résidu fm doit être un nombre fini.")

        if fm == 0:
            return m
        
        elif (fa > 0 and fm < 0) or (fa < 0 and fm > 0):
            b = m
            fb = fm

        else:
            a = m
            fa = fm

    if b - a > tolerance:
        raise RuntimeError("La dichotomie n'a pas convergé.")

    m = (a + b) / 2
    return m


def resolve_angular_collisions(
    positions: dict[str, float],
    minimum_separation: float = 15.0,
    tolerance: float = 0.001,
    max_iterations: int = 500
) -> dict[str, float]:
    
    # Clauses de garde
    for item, angle in positions.items():
        if not math.isfinite(angle) or angle < 0 or angle >= 360:
            raise ValueError(f"L'angle associé à {item} doit être fini et compris entre 0° inclus et 360° exclu.")
    
    if not math.isfinite(minimum_separation) or minimum_separation <= 0:
        raise ValueError("La séparation minimale choisie n'est pas un nombre valide.")

    if not math.isfinite(tolerance) or tolerance < 0 or tolerance >= minimum_separation:
        raise ValueError("La tolérance doit être finie, positive ou nulle et strictement inférieure à la séparation minimale.")

    if type(max_iterations) is not int or max_iterations <=0 :
        raise ValueError("Le nombre d'itérations maximum doit être un entier strictement positif.")
    
    if len(positions) < 2:
        return positions.copy()
    
    # Rangement des planètes par longitude croissante
    sorted_items = sorted(
        positions.items(),
        key=lambda item: item[1]
    )

    # Récupérer les couples du dictionnaire
    # Expression	        Éléments récupérés
    # positions.keys()	    """Soleil"""
    # positions.values()	30
    # positions.items()	    "(""Soleil"", 30)"
    # C'est la troisième méthode qui nous intéresse.

    # Accéder à la longitude
    # Notre variable item représentera donc un tuple.
    # item = ("Soleil", 30) / item[0] = "Soleil" / item[1] = 30

    iteration = 0
    display_positions = positions.copy()
    correction_applied = True

    if len(sorted_items) * minimum_separation > 360:
        raise ValueError("La séparation minimale est trop grande pour le nombre d'items.")

    while correction_applied and iteration < max_iterations:

        correction_applied = False

        for index, current_item in enumerate(sorted_items):
            next_item = sorted_items[(index + 1) % len(sorted_items)]
            
            item_1 = current_item[0]
            item_2 = next_item[0]
            # current_item = ("Soleil", 30)
            # next_item = ("Lune", 33)

            angle_1 = display_positions[item_1]
            angle_2 = display_positions[item_2]

            distance = (angle_2 - angle_1)
            
            if index == len(sorted_items) - 1:
                distance += 360
            
            if distance < minimum_separation - tolerance:
                correction_applied = True
                missing_distance = minimum_separation - distance
                correction = missing_distance/2

                display_positions[item_1] = (angle_1 - correction)
                display_positions[item_2] = (angle_2 + correction)

        iteration += 1

    for index, current_item in enumerate(sorted_items):
        next_item = sorted_items[(index + 1) % len(sorted_items)]
    
        item_1 = current_item[0]
        item_2 = next_item[0]

        angle_1 = display_positions[item_1]
        angle_2 = display_positions[item_2]

        distance = angle_2 - angle_1
        if index == len(sorted_items) - 1:
            distance += 360
    
        if distance < minimum_separation - tolerance:
            raise RuntimeError("Impossible de résoudre les collisions dans le nombre d'itérations autorisé.")

    for item, angle in display_positions.items():
        display_positions[item] = angle % 360

    return display_positions
    