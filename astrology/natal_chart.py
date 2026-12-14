from models import ChartParameters, NatalChart

from datetime import datetime

from api.astronomy import get_all_planets_positions

from astronomy.time_calculations import (get_julian_day, get_mean_obliquity, get_local_sidereal_time, 
                                         get_local_sidereal_angle_radians)

from astronomy.coordinates import get_ascendant_and_descendant, get_medium_coeli_and_imum_coeli

from astrology.aspects import get_planetary_aspects

from astrology.houses import get_houses_longitudes, get_planet_position_in_house



def calculate_natal_chart(chart_parameters: ChartParameters) -> NatalChart:

    positions = get_all_planets_positions(chart_parameters.start_time_utc)

    # Calcul de l'ascendant et du descendant
    date_utc = datetime.strptime(chart_parameters.start_time_utc, "%Y-%m-%d %H:%M")
    julian_day = get_julian_day(date_utc.day, date_utc.month, date_utc.year, 
                                date_utc.hour, date_utc.minute, date_utc.second)
    mean_obliquity = get_mean_obliquity(julian_day)
    local_sidereal_time = get_local_sidereal_time(julian_day, chart_parameters.location.longitude)
    local_sidereal_angle_radians = get_local_sidereal_angle_radians(local_sidereal_time)

    ascendant_error = None
    houses_error = None
    houses_longitudes = None

    try:
        ascendant, descendant = get_ascendant_and_descendant(local_sidereal_angle_radians, chart_parameters.location.latitude, mean_obliquity)

    except ValueError as error:
        ascendant_error = str(error)
        houses_error = "Impossible de calculer les maisons sans ascendant ni descendant."
        ascendant = None
        descendant = None
        
        
    # Calcul : Milieu du Ciel, Fond du Ciel
    medium_coeli, imum_coeli = get_medium_coeli_and_imum_coeli(local_sidereal_angle_radians, mean_obliquity)

    # Calcul des aspects pour chaque "positions"
    aspects = get_planetary_aspects(positions, chart_parameters.orb)

    
    if ascendant is not None and descendant is not None:

        try:
            # Calcul : Maisons et positions des planètes dans les maisons
            houses_longitudes = get_houses_longitudes(
            ascendant, 
            imum_coeli, 
            descendant, 
            medium_coeli, 
            local_sidereal_angle_radians, 
            chart_parameters.location.latitude, 
            mean_obliquity,
            max_iterations=100,
            choice=chart_parameters.domification_choice,
            )
    
        except ValueError as error:

            houses_error = str(error)
            # Dans get_houses_longitudes()
            # Lorsque la latitude est incompatible avec Placidus, une instruction de ce genre est exécutée :
            # raise ValueError("Le système Placidus n'est pas défini aux latitudes polaires.")
            # Python crée un objet de type ValueError contenant ce message.
            # Voici trois scénarios possibles :
            # Calcul réussi	None
            # Placidus impossible aux latitudes polaires	"Le système Placidus n'est pas défini aux latitudes polaires."
            # Échec de convergence (exemple hypothétique)	"Le calcul n'a pas convergé."
            # Le message s'adapte donc automatiquement à l'exception rencontrée.
    
    planets_in_houses = None
    
    if houses_longitudes is not None:
        planets_in_houses = get_planet_position_in_house(houses_longitudes, positions)

    natal_chart = NatalChart(
        chart_parameters=chart_parameters,
        positions=positions,
        ascendant=ascendant,
        descendant=descendant,
        medium_coeli=medium_coeli,
        imum_coeli=imum_coeli,
        aspects=aspects,
        houses_longitudes=houses_longitudes,
        planets_in_houses=planets_in_houses,
        houses_error=houses_error,
        ascendant_error=ascendant_error
    )

    return natal_chart

   