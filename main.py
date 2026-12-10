from display import (astro_logik_presentation, display_start_time, display_planetary_aspects, display_available_cities, 
                     display_double_calculation_message, display_ascendant_and_descendant, display_sun_position,
                     display_medium_coeli_and_imum_coeli, display_planets_positions)

from user_input import get_date_and_time, get_city_data, get_city_name, ask_ambiguous_time, get_house_domification_system
from dates_and_time import get_timezone, convert_to_utc, analyze_local_time

from api.geography import search_cities

from models import Location, ChartParameters

from astrology.natal_chart import calculate_natal_chart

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
        
        natal_chart = calculate_natal_chart(chart_parameters)
        

        # Affichage : date et heure
        display_start_time(chart_parameters.start_time, chart_parameters.start_time_utc)

        # Affichage : signe solaire
        display_sun_position(natal_chart.positions)
        
        # Affichage : ascendant et descendant
        display_ascendant_and_descendant(natal_chart.ascendant, natal_chart.descendant)

        # Affichage : Milieu du Ciel, Fond du Ciel
        display_medium_coeli_and_imum_coeli(natal_chart.medium_coeli, natal_chart.imum_coeli)
        
        # Affichage : aspects des planètes
        display_planetary_aspects(natal_chart.aspects)

        if natal_chart.houses_error is not None:
            print(natal_chart.houses_error)

        # Affichage : position des planètes dans les maisons
        display_planets_positions(natal_chart.positions, natal_chart.planets_in_houses)

if __name__ == "__main__":
    main()