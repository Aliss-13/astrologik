import pytest
from models import Location, ChartParameters, NatalChart
from astrology.natal_chart import calculate_natal_chart
import astrology.natal_chart

# python -m pytest tests/test_calculate_natal_chart.py -v

@pytest.fixture
def expected_positions():

    return {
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


@pytest.fixture
def expected_aspects():
    return [ 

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


@pytest.fixture
def mock_planetary_positions(monkeypatch, expected_positions):

    def fake_get_all_planets_positions(start_time_utc):
        return expected_positions.copy()

    monkeypatch.setattr(
        astrology.natal_chart,
        "get_all_planets_positions",
        fake_get_all_planets_positions
    )
    # monkeypatch doit cibler le module dans lequel la fonction est utilisée, et non nécessairement celui où elle est définie.


def test_calculate_natal_chart(expected_positions, expected_aspects, mock_planetary_positions):
	# VS Code (via Pylance, généralement) affiche en grisé les paramètres qui ne sont pas directement utilisés dans le corps d'une fonction.
    # Pylance constate que tu ne fais jamais référence à mock_planetary_positions dans le corps du test. 
    # Mais Pytest, lui, utilise ce paramètre pour déclencher l'exécution de la fixture.
    # C'est la différence entre utiliser la valeur retournée par une fixture et utiliser les effets de son exécution.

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

    expected_ascendant = 355.177135
    expected_descendant = 175.177135
    expected_medium_coeli = 267.952178
    expected_imum_coeli = 87.952178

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
    assert natal_chart.ascendant_error is None


def test_calculate_natal_chart_tromso(monkeypatch, expected_positions, expected_aspects, mock_planetary_positions): # Placidus, latitudes polaires
	
    location = Location(
        location_name="Tromsø",
        latitude=69.6492,
        longitude=18.9553
    )

    chart_parameters = ChartParameters(
        start_time="2000-01-01 12:00",
        start_time_utc="2000-01-01 11:00",
        location=location,
        timezone_name="Europe/Oslo",
        domification_choice="1",
        orb=5.0
        )

    expected_ascendant = 306.484192
    expected_descendant = 126.484192
    expected_medium_coeli = 283.229030
    expected_imum_coeli = 103.229030

    expected_houses_error = "Le système Placidus n'est pas défini aux latitudes polaires."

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

    assert natal_chart.houses_longitudes is None
    assert natal_chart.planets_in_houses is None
    assert natal_chart.houses_error == expected_houses_error
    assert natal_chart.ascendant_error is None


def test_calculate_natal_chart_geographic_pole(
    expected_positions,
    expected_aspects,
    mock_planetary_positions
):
    
    location = Location(
        location_name="Pôle Nord",
        latitude=90.0,
        longitude=0.0
    )
    # La longitude et le fuseau horaire sont ici des conventions choisies pour notre test : 
    # au pôle Nord, tous les méridiens convergent.
    
    chart_parameters = ChartParameters(
        start_time="2000-01-01 11:00",
        start_time_utc="2000-01-01 11:00",
        location=location,
        timezone_name="UTC", # Nom conventionnel du fuseau horaire du Pôle Nord
        domification_choice="1",
        orb=5.0
        )

    expected_medium_coeli = 265.7961073807034
    expected_imum_coeli = 85.7961073807034
    
    expected_ascendant_error = "Une latitude de valeur absolue 90° ne permet pas de définir un ascendant."
    expected_houses_error = "Impossible de calculer les maisons sans ascendant ni descendant."
    
    natal_chart = calculate_natal_chart(chart_parameters)

    assert isinstance(natal_chart, NatalChart)
    assert natal_chart.chart_parameters == chart_parameters
    assert natal_chart.positions == expected_positions
    assert natal_chart.ascendant is None
    assert natal_chart.descendant is None
    assert natal_chart.medium_coeli == pytest.approx(expected_medium_coeli, abs=0.01)
    assert natal_chart.imum_coeli == pytest.approx(expected_imum_coeli, abs=0.01)
    
    for expected_aspect in expected_aspects:
        assert expected_aspect in natal_chart.aspects
    
    assert natal_chart.houses_longitudes is None
    assert natal_chart.planets_in_houses is None
    assert natal_chart.houses_error == expected_houses_error
    assert natal_chart.ascendant_error == expected_ascendant_error



@pytest.mark.parametrize(
    "domification_choice, expected_houses_longitudes, expected_planets_in_houses",
    [
        (  
            "2", 
            (306.491696, 336.491696, 6.491696, 36.491696, 66.491696, 96.491696, 126.491696, 156.491696, 186.491696, 216.491696, 246.491696, 276.491696), 
            {
                "Soleil": 12,
                "Lune": 6,
                "Mercure": 12,
                "Vénus": 10,
                "Mars": 3,
                "Jupiter": 4,
                "Saturne": 7,
                "Uranus": 1,
                "Neptune": 1,
                "Pluton": 11,
            }
        ),

        (
            "3", 
            (306.491696, 358.737474, 50.983252, 103.229030, 110.983252, 118.737474, 126.491696, 178.737474, 230.983252, 283.229030, 290.983252, 298.737474), 
            {
                "Soleil": 9,
                "Lune": 3,
                "Mercure": 9,
                "Vénus": 8,
                "Mars": 2,
                "Jupiter": 2,
                "Saturne": 7,
                "Uranus": 1,
                "Neptune": 1,
                "Pluton": 9,
            }
        ),

        (
            "4", 
            (300, 330, 0, 30, 60, 90, 120, 150, 180, 210, 240, 270), 
            {
                "Soleil": 12,
                "Lune": 6,
                "Mercure": 12,
                "Vénus": 10,
                "Mars": 3,
                "Jupiter": 4,
                "Saturne": 7,
                "Uranus": 1,
                "Neptune": 1,
                "Pluton": 11,
            }
        )
    ]
)

def test_calculate_natal_chart_tromso_valid_houses(expected_positions, expected_aspects, mock_planetary_positions, domification_choice, expected_houses_longitudes, expected_planets_in_houses):
	
    location = Location(
        location_name="Tromsø",
        latitude=69.6492,
        longitude=18.9553
    )

    chart_parameters = ChartParameters(
        start_time="2000-01-01 12:00",
        start_time_utc="2000-01-01 11:00",
        location=location,
        timezone_name="Europe/Oslo",
        domification_choice=domification_choice,
        orb=5.0
        )

    expected_ascendant = 306.491696
    expected_descendant = 126.491696
    expected_medium_coeli = 283.229030
    expected_imum_coeli = 103.229030
    
    natal_chart = calculate_natal_chart(chart_parameters)
    
    assert isinstance(natal_chart, NatalChart)
    assert isinstance(natal_chart.houses_longitudes, tuple)
    assert len(natal_chart.houses_longitudes) == 12

    assert natal_chart.chart_parameters == chart_parameters
    assert natal_chart.positions == expected_positions
    assert natal_chart.ascendant == pytest.approx(expected_ascendant, abs=0.01)
    assert natal_chart.descendant == pytest.approx(expected_descendant, abs=0.01)
    assert natal_chart.medium_coeli == pytest.approx(expected_medium_coeli, abs=0.01)
    assert natal_chart.imum_coeli == pytest.approx(expected_imum_coeli, abs=0.01)
    
    for expected_aspect in expected_aspects:
        assert expected_aspect in natal_chart.aspects
    
    assert natal_chart.houses_longitudes == pytest.approx(expected_houses_longitudes, abs=0.01)
    assert natal_chart.planets_in_houses == expected_planets_in_houses
    assert natal_chart.houses_error is None
    assert natal_chart.ascendant_error is None