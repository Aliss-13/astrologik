import pytest
from models import Location, ChartParameters, NatalChart
from astrology.natal_chart import calculate_natal_chart
import astrology.natal_chart

# python -m pytest tests/test_calculate_natal_chart.py -v


def test_calculate_natal_chart(monkeypatch):
	
    location = Location(
        location_name="Paris",
        latitude=48.8566,
        longitude=2.3522
    )

    chart_parameters = ChartParameters(
        start_time="2000-01-01 12:00",
        start_time_utc="2000-01-01 11:00",
        location=location,
        timezone_name="Europe/Paris",
        domification_choice="1",
        orb=5.0
        )
    
    expected_positions = {
        "Soleil": 280.0,
        "Lune": 100.0,
        "Mercure": 282.0,
        "Vénus": 220.0,
        "Mars": 10.0,
        "Jupiter": 40.0,
        "Saturne": 130.0,
        "Uranus": 310.0,
        "Neptune": 315.0,
        "Pluton": 250.0
    }

    expected_ascendant = 355.177135
    expected_descendant = 175.177135
    expected_medium_coeli = 267.952178
    expected_imum_coeli = 87.952178

    expected_aspects = [ 

        {
            "planet_1": "Soleil",
            "planet_2": "Lune",
            "aspect": "Opposition",
            "distance": 180.0,
            "effective_orb": 0.0
        },

        {
            "planet_1": "Soleil",
            "planet_2": "Mercure",
            "aspect": "Conjonction",
            "distance": 2.0,
            "effective_orb": 2.0
        },

        {
            "planet_1": "Soleil",
            "planet_2": "Vénus",
            "aspect": "Sextile",
            "distance": 60.0,
            "effective_orb": 0.0
        },

        {
            "planet_1": "Soleil",
            "planet_2": "Mars",
            "aspect": "Carré",
            "distance": 90.0,
            "effective_orb": 0.0
        },

        {
            "planet_1": "Lune",
            "planet_2": "Vénus",
            "aspect": "Trigone",
            "distance": 120.0,
            "effective_orb": 0.0
        }

    ]

    expected_houses_longitudes = (
        355.177135,
        42.676012,
        68.546331,
        87.952178,
        106.978187,
        131.313589,
        175.177135,
        222.676012,
        248.546331,
        267.952178,
        286.978187,
        311.313589
    )

    expected_planets_in_houses = {
        "Soleil": 10,
        "Lune": 4,
        "Mercure": 10,
        "Vénus": 7,
        "Mars": 1,
        "Jupiter": 1,
        "Saturne": 5,
        "Uranus": 11,
        "Neptune": 12,
        "Pluton": 9,
    }

    def fake_get_all_planets_positions(start_time_utc):
        return expected_positions.copy()
    
        # Astres	           Distance	        Aspect
        # Soleil / Lune	           180°	        Opposition
        # Soleil / Mercure	         2°	        Conjonction
        # Soleil / Vénus	        60°	        Sextile
        # Soleil / Mars	            90°	        Carré
        # Lune / Vénus	           120°	        Trigone

        # Je viens d'effectuer le calcul avec Swiss Ephemeris en utilisant les paramètres suivants : 
        # Paris, latitude 48.8566°, longitude 2.3522°, le 1er janvier 2000 à 11 h UTC.
        # Angle	            Valeur de référence
        # Ascendant	                355.177135°
        # Descendant	            175.177135°
        # Milieu du Ciel	        267.952178°
        # Fond du Ciel	             87.952178°

    monkeypatch.setattr(
        astrology.natal_chart,
        "get_all_planets_positions",
        fake_get_all_planets_positions
    )
    # monkeypatch doit cibler le module dans lequel la fonction est utilisée, et non nécessairement celui où elle est définie.

    natal_chart = calculate_natal_chart(chart_parameters)

    assert isinstance(natal_chart, NatalChart)
    assert natal_chart.chart_parameters == chart_parameters
    assert natal_chart.positions == expected_positions
    assert natal_chart.ascendant == pytest.approx(expected_ascendant, abs=0.01)
    assert natal_chart.descendant == pytest.approx(expected_descendant, abs=0.01)
    assert natal_chart.medium_coeli == pytest.approx(expected_medium_coeli, abs=0.01)
    assert natal_chart.imum_coeli == pytest.approx(expected_imum_coeli, abs=0.01)

    for expected_aspect in expected_aspects:
        assert expected_aspect in natal_chart.aspects

    assert isinstance(natal_chart.houses_longitudes, tuple)
    assert len(natal_chart.houses_longitudes) == 12
    assert natal_chart.houses_longitudes == pytest.approx(expected_houses_longitudes, abs=0.01)
    assert natal_chart.planets_in_houses == expected_planets_in_houses
    assert natal_chart.houses_error is None
    