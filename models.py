from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class Location:
    location_name: str
    latitude: float
    longitude: float


@dataclass(frozen=True, slots=True)
class ChartParameters:
    start_time: str
    start_time_utc: str
    location: Location
    timezone_name: str
    domification_choice: str
    orb: float


@dataclass(frozen=True, slots=True)
class NatalChart:
    chart_parameters: ChartParameters	
    positions: dict[str, float]	
    ascendant: float | None	
    descendant: float | None	
    medium_coeli: float	
    imum_coeli: float	
    aspects: list[dict[str, str | float]]
    houses_longitudes: tuple[float, ...] | None
    planets_in_houses: dict[str, int] | None
    houses_error: str | None
    ascendant_error: str | None
    

# Trois décisions de conception :
# - Conserver les paramètres d'origine grâce à la composition d'objets.
# - Conserver uniquement les résultats finaux, pas les calculs intermédiaires.
# - Autoriser l'absence des résultats de domification avec | None.
# Nous acceptons pour l'instant l'immuabilité superficielle de nos collections.


# houses_error: str | None a plusieurs avantages :
# - Le message reste associé au thème natal concerné.
# - Nous conservons un unique objet de retour.
# - Nous pourrons consulter ou sauvegarder cette information ultérieurement.
# - Notre moteur de calcul reste indépendant de l'affichage.