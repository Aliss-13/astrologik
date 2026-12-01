from validation.swiss_ephemeris_validation import comparison_cusps_houses
import pytest

armc = 120.0
latitude = 45.0
mean_obliquity = 23.44

expected = (
    202.75030238854683,
    230.00464628393274,
    262.22486018752033,
    297.91042265444037,
    331.681737894744,
    0.0,
    22.750302388546856,
    50.00464628393274,
    82.22486018752033,
    117.91042265444037,
    151.681737894744,
    180.0
)

# python -m pytest validation/test_swiss_ephemeris_validation.py -v


#Variation de la latitude
# ARMC	    Latitude	Obliquité	Configuration
# 120°	    45°	        23.44°	    Notre cas initial
# 120°	    −45°	    23.44°	    Hémisphère sud
# 120°	    0°	        23.44°	    Équateur
# 120°	    65°	        23.44°	    Proche du cercle polaire nord
# 120°	    −65°	    23.44°	    Proche du cercle polaire sud
# comparison_cusps_houses(armc, latitude, mean_obliquity)

@pytest.mark.parametrize(
    "latitude, expected", [(45, (0,)*12), (-45, (0,)*12), (0, (0,)*12), (65, (0,)*12), (-65, (0,)*12)]
)

def test_comparison_cusps_houses_latitude_variation(latitude, expected):
    result = comparison_cusps_houses(120, latitude, 23.44)
    assert result == pytest.approx(expected, abs=1e-6, rel=0)


# Variation de l'angle sidéral local.
# - Latitude : 45°.
# - Obliquité : 23,44°.

# ARMC	    Intérêt du cas              Tuple
# 0°	    Origine du repère           (0, 45, 23.44)
# 45°	    Position intermédiaire      (45, 45, 23.44)
# 90°	    Premier quart de cercle     (90, 45, 23.44)
# 180°	    Demi-tour                   (180, 45, 23.44)
# 270°	    Troisième quart de cercle   (270, 45, 23.44)
# 315°	    Position intermédiaire      (315, 45, 23.44)
# 359.99°	Proximité du passage à 0°   (359.99, 45, 23.44)

@pytest.mark.parametrize(
    "armc, expected", [(45, (0,)*12), (90, (0,)*12), (0, (0,)*12), (180, (0,)*12), (270, (0,)*12), (315, (0,)*12), (359.99, (0,)*12)]
)

def test_comparison_cusps_houses_armc_variation(armc, expected):
    result = comparison_cusps_houses(armc, 45, 23.44)
    assert result == pytest.approx(expected, abs=1e-6, rel=0)


# Variation de l'obliquité
# - ARMC : 120° 
# - latitude : 45°.

# Obliquité	    Tuple                   Intérêt du cas
# 0°	        (120, 45, 0.1)            Cas théorique sans inclinaison Swiss Ephemeris a rejeté notre configuration à ε = 0°, 
#                                       mais accepté celle à ε = 0,1°. La cause interne exacte reste inconnue.
# 10°	        (120, 45, 10)           Faible inclinaison
# 22°	        (120, 45, 22)           Inclinaison inférieure à l'actuelle
# 23,44°	    (120, 45, 23.44)        Valeur terrestre de référence
# 24°	        (120, 45, 24)           Inclinaison supérieure à l'actuelle
# 35°	        (120, 45, 35)           Forte inclinaison théorique
# Les valeurs extrêmes sont volontairement artificielles : nous cherchons à éprouver nos équations mathématiques, 
# pas à reproduire uniquement des configurations terrestres contemporaines.

@pytest.mark.parametrize(
    "mean_obliquity, expected", [(0.1, (0,)*12), (10, (0,)*12), (22, (0,)*12), (23.44, (0,)*12), (24, (0,)*12), (35, (0,)*12)]
)

def test_comparison_cusps_houses_mean_obliquity_variation(mean_obliquity, expected):
    result = comparison_cusps_houses(120, 45, mean_obliquity)
    assert result == pytest.approx(expected, abs=1e-6, rel=0)


# ARMC	    Latitude	    Obliquité       Tuple
# 15°	    −30°	        23,44°          (15, -30, 23.44)
# 225°	    −45°	        23,44°          (225, -45, 23.44)
# 359,99°	−65°	        23,44°          (359.99, -65, 23.44)
# 0,01°	    65°	            23,44°          (0.01, 65, 23.44)
# 135°	    50°	            35°             (135, 50, 35)
# 280°	    −50°	        35°             (280, -50, 35)
# 75°	    0°	            0,1°            (75, 0, 0.1)
# 200°	    66,5°	        23,44°          (200, 66.5, 23.44)
# 310°	    −66,5°	        23,44°          (310, -66.5, 23.44)

@pytest.mark.parametrize(
    "armc, latitude, mean_obliquity, expected", 
    [
        (15, -30, 23.44, (0,)*12), 
        (225, -45, 23.44, (0,)*12), 
        (359.99, -65, 23.44, (0,)*12), 
        (0.01, 65, 23.44, (0,)*12), 
        (135, 50, 35, (0,)*12), 
        (280, -50, 35, (0,)*12),
        (75, 0, 0.1, (0,)*12),
        (200, 66.5, 23.44, (0,)*12),
        (310, -66.5, 23.44, (0,)*12)
    ]
)

def test_comparison_cusps_houses(armc, latitude, mean_obliquity, expected):
    result = comparison_cusps_houses(armc, latitude, mean_obliquity)
    assert result == pytest.approx(expected, abs=1e-6, rel=0)


# Latitude	    Obliquité	    Comportement attendu d'ASTROLOGIK
# 66,56°	    23,44°	        ValueError
# −66,56°	    23,44°	        ValueError
# 70°	        23,44°	        ValueError
# −70°	        23,44°	        ValueError
# 80°	        23,44°	        ValueError
# −80°	        23,44°	        ValueError