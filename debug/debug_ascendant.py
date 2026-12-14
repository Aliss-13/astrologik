from astronomy.time_calculations import (
    get_julian_day,
    get_mean_obliquity,
    get_local_sidereal_time,
    get_local_sidereal_angle_radians
)

from astronomy.coordinates import (
    get_declination, 
    get_right_ascension,
    get_hour_angle,
    get_altitude)

# python -m debug.debug_ascendant

latitude = 69.6492
longitude = 18.9553

candidate_1 = 126.49169587896957
candidate_2 = (candidate_1 + 180) % 360

julian_day = get_julian_day(1, 1, 2000, 11, 0, 0)
mean_obliquity = get_mean_obliquity(julian_day)
local_sidereal_time = get_local_sidereal_time(julian_day, longitude)
local_sidereal_angle = get_local_sidereal_angle_radians(local_sidereal_time)

candidates = [candidate_1, candidate_2]

for candidate in candidates:

    right_ascension = get_right_ascension(candidate, mean_obliquity)
    declination = get_declination(candidate, mean_obliquity)
    hour_angle = get_hour_angle(local_sidereal_angle, right_ascension)
    altitude = get_altitude(latitude, declination, hour_angle)

    print(f"\nLongitude écliptique : {candidate:.6f}°")
    print(f"Ascension droite : {right_ascension:.6f}°")
    print(f"Déclinaison : {declination:.6f}°")
    print(f"Angle horaire : {hour_angle:.6f}°")
    print(f"Hauteur : {altitude:.6f}°")
    print(f"Angle sidéral local : {local_sidereal_angle!r}")
    print(f"Obliquité moyenne : {mean_obliquity!r}") # Le !r permet ici de récupérer la représentation du flottant sans imposer d'arrondi d'affichage.