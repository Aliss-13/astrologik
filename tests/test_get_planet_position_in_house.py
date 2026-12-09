from astrology.houses import get_planet_position_in_house

import pytest

# python -m pytest tests/test_get_planet_position_in_house.py -v

@pytest.mark.parametrize(
    "houses, longitudes, expected",
    [
        (
            (210, 230, 250, 270, 310, 350, 30, 50, 70, 90, 130, 170), 

            {
                "Saturne": 210, # Saturne	  210°	   Première cuspide
                "Jupiter": 220, # Jupiter	  220°	   Intérieur d'une maison classique
                "Soleil": 350,  # Soleil	  350°	   Début d'une maison traversant 0°
                "Mars": 355,    # Mars	      355°	   Avant le passage par 0°
                "Lune": 0,      # Lune	        0°	   Passage exact par 0°
                "Vénus": 15,    # Vénus	       15°	   Après le passage par 0°
                "Mercure": 30,  # Mercure	   30°	   Frontière entre deux maisons
                "Neptune": 190  # Neptune	  190°	   Dernière maison
            },

            {
                "Saturne": 1, 
                "Jupiter": 1, 
                "Soleil": 6, 
                "Mars": 6, 
                "Lune": 6, 
                "Vénus": 6, 
                "Mercure": 7, 
                "Neptune": 12
            }
        ),

        ((210, 230, 250, 270, 310, 350, 30, 50, 70, 90, 130, 170), {}, {}),

        (
            (210, 230, 250, 270, 310, 350, 30, 50, 70, 90, 130, 170), 
        
            {
                "P1": 210, 
                "P2": 230, 
                "P3": 250,
                "P4": 270,
                "P5": 310,
                "P6": 350,
                "P7": 30,
                "P8": 50,
                "P9": 70,
                "P10": 90,
                "P11": 130,
                "P12": 170
            },
        
            {
                "P1": 1, 
                "P2": 2, 
                "P3": 3,
                "P4": 4,
                "P5": 5,
                "P6": 6,
                "P7": 7,
                "P8": 8,
                "P9": 9,
                "P10": 10,
                "P11": 11,
                "P12": 12
            },
        )
    ]
)

def test_get_planet_position_in_house(houses, longitudes, expected):
    result = get_planet_position_in_house(houses, longitudes)
    assert result == expected