from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class Location:
    location_name: str
    latitude: float
    longitude: float


@dataclass(frozen=True, slots=True)
class ChartParameters:
    start_time: str
    start_time_utc: str
    location: Location
    timezone_name: str
    domification_choice: str
    orb: float