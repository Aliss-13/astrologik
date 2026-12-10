from display import (astro_logik_presentation, display_start_time, display_planetary_aspects, display_available_cities, 
                     display_double_calculation_message, display_ascendant_and_descendant, display_sun_position,
                     display_medium_coeli_and_imum_coeli, display_planets_positions)

from user_input import get_date_and_time, get_city_data, get_city_name, ask_ambiguous_time, get_house_domification_system
from dates_and_time import get_timezone, convert_to_utc, analyze_local_time

from api.astronomy import get_all_planets_positions
from api.geography import search_cities

from astrology.aspects import get_planetary_aspects
from astrology.houses import get_houses_longitudes, get_planet_position_in_house

from astronomy.time_calculations import (get_julian_day, get_mean_obliquity, get_local_sidereal_time, 
                                         get_local_sidereal_angle_radians)
from astronomy.coordinates import get_ascendant_and_descendant, get_medium_coeli_and_imum_coeli

from datetime import datetime

from models import Location, ChartParameters

# Choix ville
def city_choice() -> Location | None:

    city = get_city_name() # Saisie utilisateur ville recherchée
    if not city:
        return

    available_cities = search_cities(city) # Recherche
    if not available_cities:
        print("Aucune ville ne correspond.")
        return

    display_available_cities(available_cities) # Affichage des villes trouvées

    chosen_city = get_city_data(available_cities) # Sélection de l'utilisateur parmi les villes trouvées
    if not chosen_city:
        return

    location_name = chosen_city['display_name']

    print(f"Ville choisie : {location_name}")

    latitude = float(chosen_city["lat"])
    longitude = float(chosen_city["lon"])

    location = Location(
        location_name=location_name,
        latitude=latitude,
        longitude=longitude
    )

    return location


def main():

    # Présentation
    astro_logik_presentation()


    # Récupération date et heure locales
    start_time = get_date_and_time()
    if not start_time:
        return


    # Récupération ville avec info latitude, longitude
    location = city_choice()
    if not location:
        return

    # Récupération fuseau horaire
    timezone_name = get_timezone(location.latitude, location.longitude)
    if not timezone_name:
        return

    # Conversion utc
    time_status, date_first, date_second = analyze_local_time(start_time, timezone_name)

    choice = None

    if time_status == "non_existent_time":
        print("Heure inexistante.")
        return

    if time_status == "ambiguous_time":
        choice = ask_ambiguous_time()
        if choice == "3":
            display_double_calculation_message()

    start_times_utc = convert_to_utc(time_status, date_first, date_second, choice)

    print(f"Fuseau horaire : {timezone_name}")
    print(f"Heure locale : {start_time}")

    # Choix du système de domification
    domification_choice = get_house_domification_system()

    for start_time_utc_item in start_times_utc:

        chart_parameters = ChartParameters(
            start_time=start_time,
            start_time_utc=start_time_utc_item,
            location=location,
            timezone_name=timezone_name,
            domification_choice=domification_choice,
            orb=5.0
            )

        # Récupération des données : position des planètes
        positions = get_all_planets_positions(chart_parameters.start_time_utc)

        # Affichage : date et heure
        display_start_time(chart_parameters.start_time, chart_parameters.start_time_utc)

        # Affichage : signe solaire
        display_sun_position(positions)
        
        # Calcul de l'ascendant et du descendant
        date_utc = datetime.strptime(chart_parameters.start_time_utc, "%Y-%m-%d %H:%M")
        julian_day = get_julian_day(date_utc.day, date_utc.month, date_utc.year, 
                                    date_utc.hour, date_utc.minute, date_utc.second)
        mean_obliquity = get_mean_obliquity(julian_day)
        local_sidereal_time = get_local_sidereal_time(julian_day, chart_parameters.location.longitude)
        local_sidereal_angle_radians = get_local_sidereal_angle_radians(local_sidereal_time)
        ascendant, descendant = get_ascendant_and_descendant(local_sidereal_angle_radians, chart_parameters.location.latitude, mean_obliquity)

        # Affichage : ascendant et descendant
        display_ascendant_and_descendant(ascendant, descendant)

        # Calcul : Milieu du Ciel, Fond du Ciel
        medium_coeli, imum_coeli = get_medium_coeli_and_imum_coeli(local_sidereal_angle_radians, mean_obliquity)

        # Affichage : Milieu du Ciel, Fond du Ciel
        display_medium_coeli_and_imum_coeli(medium_coeli, imum_coeli)

        # Calcul des aspects pour chaque "positions"
        aspects = get_planetary_aspects(positions, chart_parameters.orb)
        
        # Affichage : aspects des planètes
        display_planetary_aspects(aspects)

        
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
            print(f"\n{error}")
            houses_longitudes = None


        planets_in_houses = None

        if houses_longitudes:
            planets_in_houses = get_planet_position_in_house(houses_longitudes, positions)

        # Affichage : position des planètes dans les maisons
        display_planets_positions(positions, planets_in_houses)

if __name__ == "__main__":
    main()