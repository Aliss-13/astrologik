import math

# ======================================== Calcul de l'orientation ========================================

def get_theta_offset(ascendant: float | None) -> float:
    if ascendant is not None:
        theta_offset = 180 - ascendant
    else:
        theta_offset = 180

    return theta_offset

    # La distinction importante :
    # - ascendant : une donnée astrologique.
    # - theta_offset : une donnée graphique dérivée d'une donnée astrologique.
    # - ax.set_theta_offset() : l'application de cette donnée à notre représentation graphique.

# ======================================== Récupération des angles ========================================

def get_chart_angles(
    ascendant: float | None,
    descendant: float | None,
    mc: float,
    ic: float
) -> dict[str, float]:

    chart_angles = {
        "MC": math.radians(mc),
        "IC": math.radians(ic)
    }

    # Ajouter l'ASC et le DESC si disponibles
    if ascendant is not None and descendant is not None:
        chart_angles["ASC"] = math.radians(ascendant)
        chart_angles["DESC"] = math.radians(descendant)

    return chart_angles


def get_circle_angles() -> list[float]:

    angles = []

    for degree in range(361):
        angles.append(math.radians(degree))

    return angles