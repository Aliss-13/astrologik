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

