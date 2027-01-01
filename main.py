from display import (astro_logik_presentation, display_natal_chart, display_available_cities, display_double_calculation_message)

from user_input import get_date_and_time, get_city_data, get_city_name, ask_ambiguous_time, get_house_domification_system
from dates_and_time import get_timezone, convert_to_utc, analyze_local_time

from api.geography import search_cities

from models import Location, ChartParameters

from astrology.calculate_natal_chart import calculate_natal_chart
from graphics.create_natal_chart_figure import create_natal_chart_figure

import matplotlib.pyplot as plt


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

        display_natal_chart(natal_chart)

        figure = create_natal_chart_figure(natal_chart) # pas besoin de récupérer chart_style avec le style par défaut

        # Chaîne initiale                 2026-10-25 00:30
        # Remplacement de l'espace        2026-10-25_00:30
        # Remplacement des deux-points    2026-10-25_00h30

        formatted_utc_time = start_time_utc_item.replace(" ", "_").replace(":", "h")
        svg_filename = f"carte_astrale_{formatted_utc_time}_UTC.svg"

        figure.savefig(svg_filename, bbox_inches="tight") # Enregistrement en SVG
        plt.show() # Affichage

        # plt.savefig(...)	    Enregistre la figure active.
        # figure.savefig(...)	Enregistre précisément cette figure.
        # plt.show()	        Affiche les figures ouvertes.


if __name__ == "__main__":
    main()
    input("\nAppuyez sur Entrée pour quitter...")


# Transformer la chaîne de caractères
# Nous allons utiliser la méthode replace() des chaînes de caractères.
# Petit rappel
# texte = "Bonjour Lulu"
# nouveau_texte = texte.replace(" ", "_")
# print(nouveau_texte) -> Bonjour_Lulu

# La signature est : str.replace(old, new, count=-1)
# old	    Sous-chaîne à remplacer
# new	    Sous-chaîne de remplacement
# count	    Nombre maximal de remplacements (facultatif, tous par défaut)
# Attention, les chaînes de caractères sont immuables : replace() retourne une nouvelle chaîne sans modifier celle d'origine.

# Enchaînement des méthodes
# Puisque replace() retourne une chaîne, nous pouvons immédiatement lui appliquer une seconde méthode replace().
# texte = "Bonjour Lulu!"
# nouveau_texte = texte.replace(" ", "_").replace("!", "?")
# print(nouveau_texte) -> Bonjour_Lulu?
# Cela s'appelle le method chaining (enchaînement de méthodes).