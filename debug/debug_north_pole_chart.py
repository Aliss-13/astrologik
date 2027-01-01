# python -m debug.debug_north_pole_chart

if __name__ == "__main__":
    from models import Location, ChartParameters
    from astrology.calculate_natal_chart import calculate_natal_chart
    from graphics.create_natal_chart_figure import create_natal_chart_figure
    import matplotlib.pyplot as plt

    location = Location(
        location_name="Pôle Nord",
        latitude=90.0,
        longitude=0.0
    )

    chart_parameters = ChartParameters(
        start_time="2000-01-01 12:00",
        start_time_utc="2000-01-01 12:00",
        location=location,
        timezone_name="UTC",
        domification_choice="1",
        orb=5.0
    )

    natal_chart = calculate_natal_chart(chart_parameters)

    print("Ascendant :", natal_chart.ascendant)
    print("Descendant :", natal_chart.descendant)
    print("Maisons :", natal_chart.houses_longitudes)

    figure = create_natal_chart_figure(natal_chart) # pas besoin de récupérer chart_style avec le style par défaut

    figure.savefig("debug_north_pole.svg", bbox_inches="tight") # Enregistrement en SVG
    plt.show() # Affichage