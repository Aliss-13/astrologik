from astronomy.coordinates import get_ascendant_and_descendant

import pytest
import math

# python -m pytest tests/test_get_ascendant_and_descendant.py -v

@pytest.mark.parametrize(
    "local_sidereal_angle, latitude, mean_obliquity, expected_ascendant, expected_descendant",
    [
        (0, 0, 23.44, 90, 270),
        (math.radians(180), 0, 23.44, 270, 90),
        (4.963277438625983, 69.6492, 23.43929112593478, 306.491696, 126.491696),
        # Rappelons pourquoi nous retenons ces deux longitudes dans cet ordre :
        # - 306,491696° : hauteur nulle et angle horaire négatif. C'est l'intersection orientale, donc l'ascendant.
        # - 126,491696° : hauteur nulle et angle horaire positif. C'est l'intersection occidentale, donc le descendant.
        # Attention, la précision de l'obliquité moyenne est très importante.
        (1.8216847850362, -69.6492, 23.43929112593478, 126.491696, 306.491696)
    ]
)

def test_get_ascendant_and_descendant(local_sidereal_angle, latitude, mean_obliquity, expected_ascendant, expected_descendant):

    ascendant, descendant = get_ascendant_and_descendant(local_sidereal_angle, latitude, mean_obliquity)
    assert ascendant == pytest.approx(expected_ascendant, abs=0.01/3600, rel=0)
    assert descendant == pytest.approx(expected_descendant, abs=0.01/3600, rel=0)
    
    # abs = 0.01/3600 :
    # - 1 degré = 60 minutes d'arc.
    # - 1 minute d'arc = 60 secondes d'arc. Donc 1 degré = 3600 secondes d'arc.
    # 0.01/3600 représente 0,01 seconde d'arc exprimée en degrés.
    # rel=0 désactive la tolérance relative, pour que seule notre limite explicite soit utilisée.

    
def test_external_reference_get_ascendant_and_descendant():

    ascendant, descendant = get_ascendant_and_descendant(4.906519730481082, 45, 23.436430013838248)
    
    assert ascendant == pytest.approx(21.00, abs=1/60, rel=0)
    assert descendant == pytest.approx(201.00, abs=1/60, rel=0)
    
    # 1/60 représente 1 minute d'arc exprimée en degrés.


@pytest.mark.parametrize(
    "local_sidereal_angle, latitude, mean_obliquity",
    [
        (math.pi / 2, -66.56, 23.44),
        (3 * math.pi / 2, 66.56, 23.44)
        
    ]
)

def test_get_ascendant_and_descendant_coincident_planes(local_sidereal_angle, latitude, mean_obliquity):
    with pytest.raises(ValueError, match="Les plans de l'écliptique et de l'horizon coïncident "
        "ou sont numériquement indiscernables. "
        "Impossible de déterminer l'ascendant et le descendant."):
        get_ascendant_and_descendant(local_sidereal_angle, latitude, mean_obliquity)


@pytest.mark.parametrize(
    "local_sidereal_angle, latitude, mean_obliquity",
    [
        (0.7423874986880318, -73.6634486645583, 23.44),
        # Dans cette configuration :
        # - La hauteur du point est nulle : il appartient à l'horizon.
        # - Son angle horaire est nul : il appartient au méridien local.
        # - Le point diamétralement opposé possède un angle horaire de ±180°.
        # - Les plans de l'écliptique et de l'horizon sont distincts.

        (3.8839801522778, 73.6634486645583, 23.44)
        # Transformation par symétrie : point diamétralement opposé sur l'écliptique.
    ]
)

def test_get_ascendant_and_descendant_meridian_intersections(local_sidereal_angle, latitude, mean_obliquity):
    with pytest.raises(ValueError, match="Impossible de distinguer l'ascendant du descendant : "
    "les points d'intersection avec l'horizon sont situés sur le méridien local."):
        get_ascendant_and_descendant(local_sidereal_angle, latitude, mean_obliquity)

        
@pytest.mark.parametrize(
    "local_sidereal_angle, latitude, mean_obliquity",
    [
        (0, -103, 23.44),
        (0, 200, 23.44)
    ]
)

def test_get_ascendant_and_descendant_invalid_latitude(local_sidereal_angle, latitude, mean_obliquity):
    with pytest.raises(ValueError, match="La latitude est hors du domaine géographique autorisé."):
        get_ascendant_and_descendant(local_sidereal_angle, latitude, mean_obliquity)


@pytest.mark.parametrize(
    "local_sidereal_angle, latitude, mean_obliquity",
        [
            (0, -90, 23.44),
            (0, 90, 23.44)
        ]
)

def test_get_ascendant_and_descendant_geographic_poles(local_sidereal_angle, latitude, mean_obliquity):
    with pytest.raises(ValueError, match="Une latitude de valeur absolue 90° ne permet pas de définir un ascendant."):
        get_ascendant_and_descendant(local_sidereal_angle, latitude, mean_obliquity)


@pytest.mark.parametrize(
    "local_sidereal_angle, latitude, mean_obliquity, expected_ascendant, expected_descendant",
        [
            (4.963277438625983, 69.6492, 23.43929112593478, 306.4916031322761, 126.4916031322761), # Nord
            (1.8216847850362, -69.6492, 23.43929112593478, 126.4916031322761, 306.4916031322761) # Sud
        ]
)

def test_external_reference_get_ascendant_and_descendant_high_latitudes(local_sidereal_angle, latitude, 
                                                                        mean_obliquity, expected_ascendant, 
                                                                        expected_descendant):
    
    ascendant, descendant = get_ascendant_and_descendant(local_sidereal_angle, latitude, mean_obliquity)

    assert ascendant == pytest.approx(expected_ascendant, abs=1/3600, rel=0)
    assert descendant == pytest.approx(expected_descendant, abs=1/3600, rel=0)


# Paramètre	    Tromsø	                Antipode de Tromsø
# Latitude	    +69,6492°	                     −69,6492°
# Longitude	    +18,9553°	                    −161,0447°
# Date UTC	    01/01/2000	                    01/01/2000
# Heure UTC	    11:00	                             11:00
# Ascendant     306,4916031322761°      126.4916031322761°