from dataclasses import dataclass
from .constants import EARTH_MASS, MOON_MASS, MOON_VELOCITY, ROCKET_MASS, ROCKET_VELOCITY

@dataclass(frozen=True)
class SimulationConfig:
    num_bodies: int = 3
    earth_mass: float = EARTH_MASS
    rocket_mass: float = ROCKET_MASS
    rocket_vx: float = ROCKET_VELOCITY[0]
    moon_mass: float | None = MOON_MASS
    moon_vx: float | None = MOON_VELOCITY[0]

    def __post_init__(self) -> None:
        if self.num_bodies not in (2, 3):
            raise ValueError("num_bodies must be 2 or 3.")

        if self.earth_mass <= 0:
            raise ValueError("earth_mass must be greater than zero.")

        if self.rocket_mass <= 0:
            raise ValueError("rocket_mass must be greater than zero.")

        if self.num_bodies == 3:
            if self.moon_mass is None or self.moon_vx is None:
                raise ValueError("Moon parameters are required when num_bodies is 3.")
            if self.moon_mass <= 0:
                raise ValueError("moon_mass must be greater than zero.")
