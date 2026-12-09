from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class Location:
    location_name: str
    latitude: float
    longitude: float