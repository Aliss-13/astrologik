from astrology.houses import get_placidus_11th_cusp_residual
import pytest
import math

# python -m pytest tests/test_get_placidus_11th_cusp_residual.py -v

@pytest.mark.parametrize(
    "ecliptic_longitude, local_sidereal_angle, latitude, mean_obliquity, expected",
    [
        (0, math.radians(330), 0, 23.44, 0),
        (0, math.radians(320), 0, 23.44, -10),
        (0, math.radians(340), 0, 23.44, 10),
        (90, math.radians(60), 45, 23.44, 8.564731)
    ]
)

def test_get_placidus_11th_cusp_residual(ecliptic_longitude, local_sidereal_angle, latitude, mean_obliquity, expected):
    result = get_placidus_11th_cusp_residual(ecliptic_longitude, local_sidereal_angle, latitude, mean_obliquity)
    assert result == pytest.approx(expected)




# ascension droite
# α = atan2(sin(λ) * cos(ε), cos(λ)) = atan2(cos(23.44), 0) = 90°
# ε (obliquité) : mean_obliquity
# λ (longitude écliptique) : ecliptic_longitude
# δ (déclinaison) : declination

# déclinaison
# δ = arcsin(sin(ε) * sin(λ)) = arcsin(sin(23.44)) = 23.44

# semi-arc diurne
# H₀ = arccos(-tan(φ) * tan(δ)) = arccos(-1 * tan(23.44)) = 

# H₀ : semi-arc diurne
# - φ : latitude géographique
# - δ : déclinaison

# angle horaire
# H = θ - α = 60 - 90 = -30
# hour_angle_180 = (-30 + 180) % 360 = 150
# hour_angle = hour_angle_180 - 180 = -30
# - H : angle horaire
# - θ : angle sidéral local
# - α : ascension droite

# résidu = hour_angle + diurnal_semi_arc/3 = -30 + 115.694193/3 = 8.56473100000000



# Variable	                Résultat
# Ascension droite α	    90°
# Déclinaison δ	            23,44°
# Semi-arc diurne H₀	    ≈ 115,694193°