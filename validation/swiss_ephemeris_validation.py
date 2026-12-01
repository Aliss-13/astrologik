import swisseph as swe
import math
from astronomy.coordinates import (
    get_ascendant_and_descendant,
    get_medium_coeli_and_imum_coeli
)

from astrology.houses import get_placidus_houses

from astrology.geometry import angular_distance

# python -m personal_notes.swiss_ephemeris_validation

print(swe.version)
help(swe.houses_armc)

armc = 120.0
latitude = 45.0
mean_obliquity = 23.44

cusps, ascmc = swe.houses_armc(armc, latitude, mean_obliquity, hsys=b'P', ascmc9=0.0)

#Maison	    Longitude écliptique
# I (ASC)	202.750302°
# II	    230.004646°
# III	    262.224860°
# IV (IC)	297.910423°
# V	        331.681738°
# VI	    0.000000°
# VII (DSC)	22.750302°
# VIII	    50.004646°
# IX	    82.224860°
# X (MC)	117.910423°
# XI	    151.681738°
# XII   	180.000000°

# Dans ton deuxième tuple, ascmc, nous savons que :
# - L'indice 0 correspond à l'ascendant.
# - L'indice 1 correspond au milieu du ciel.
# - L'indice 2 correspond à l'ARMC.

asc, desc = get_ascendant_and_descendant(math.radians(armc), latitude, mean_obliquity)
# asc = 202.75030238854683
# desc = 22.750302388546856

mc, ic = get_medium_coeli_and_imum_coeli(math.radians(armc), mean_obliquity)
# mc = 117.91042265444038
# ic = 297.91042265444037

houses = get_placidus_houses(asc, ic, desc, mc, math.radians(armc), latitude, mean_obliquity, max_iterations=100)

# 202.75030238854683
# 230.00464592979722
# 262.22486034058306
# 297.91042265444037
# 331.68173757893516
# 1.85998942470178e-07
# 22.750302388546856
# 50.00464592979723
# 82.22486034058305
# 117.91042265444038
# 151.68173757893516
# 180.0000001859989

# cusps[0], houses[0] → distance maison I
# cusps[1], houses[1] → distance maison II
# cusps[2], houses[2] → distance maison III

def comparison_cusps_houses(armc, latitude, mean_obliquity):

    local_sidereal_angle = math.radians(armc)
    cusps, ascmc = swe.houses_armc(armc, latitude, mean_obliquity, hsys=b'P', ascmc9=0.0)
    asc, desc = get_ascendant_and_descendant(local_sidereal_angle, latitude, mean_obliquity)
    mc, ic = get_medium_coeli_and_imum_coeli(local_sidereal_angle, mean_obliquity)
    houses = get_placidus_houses(asc, ic, desc, mc, local_sidereal_angle, latitude, mean_obliquity, max_iterations=100)

    # angular_distances = []
    # for swiss, astrologik in zip(cusps, houses): # fonction native de Python qui permet de parcourir plusieurs collections simultanément.
        # diff = angular_distance(swiss, astrologik)
        # angular_distances.append(diff)

    return tuple(angular_distance(swiss, astrologik) for swiss, astrologik in zip(cusps, houses, strict=True))
    # strict=True : Ajouter strict=True à zip() pour éviter de comparer silencieusement des tuples de longueurs différentes.


# tuple(expression for element in iterable)
# - expression : le calcul de la distance angulaire ;
# - element : les deux variables swiss, astrologik ;
# - iterable : ton zip().