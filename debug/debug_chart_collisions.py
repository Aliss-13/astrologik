from models import Location, ChartParameters, NatalChart
from graphics.create_natal_chart_figure import create_natal_chart_figure
from astrology.houses import get_equal_houses

import matplotlib.pyplot as plt

# python -m debug.debug_chart_collisions

positions = {
    "Soleil": 30.0,
    "Lune": 30.0,
    "Mercure": 30.0,
    "Vénus": 30.0,
    "Mars": 30.0,
    "Jupiter": 30.0,
    "Saturne": 30.0,
    "Uranus": 30.0,
    "Neptune": 30.0,
    "Pluton": 30.0
}

location = Location(
    location_name="Test graphique",
    latitude=0.0,
    longitude=0.0
)

chart_parameters = ChartParameters(
    start_time="2000-01-01 12:00",
    start_time_utc="2000-01-01 12:00",
    location=location,
    timezone_name="UTC",
    domification_choice="2",
    orb=5.0
)

natal_chart = NatalChart(
    chart_parameters=chart_parameters,
    positions=positions,
    ascendant=0,
    descendant=180,
    medium_coeli=270,
    imum_coeli=90,
    aspects=[],
    houses_longitudes=get_equal_houses(0),
    planets_in_houses=None,
    houses_error=None,
    ascendant_error=None
)

if __name__ == "__main__":
    figure = create_natal_chart_figure(natal_chart) # pas besoin de récupérer chart_style avec le style par défaut

    figure.savefig("debug_chart_collisions.svg", bbox_inches="tight") # Enregistrement en SVG
    plt.show() # Affichage