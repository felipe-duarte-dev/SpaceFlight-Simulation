from .constants import EARTH_CONVERSION_MASS, EARTH_CONVERSION_VELOCITY, EARTH_CONVERSION_DISTANCE
from .simulation_config import SimulationConfig

def mass_to_sim(mass_kg: float) -> float:
    if mass_kg <= 0:
        raise ValueError("Mass must be greater than 0")

    return mass_kg / EARTH_CONVERSION_MASS

def velocity_to_sim(velocity_kms: float) -> float:
    return velocity_kms / EARTH_CONVERSION_VELOCITY

def distance_to_sim(distance_km: float) -> float:
    if distance_km <= 0:
        raise ValueError("Distance must be greater than 0")

    return distance_km / EARTH_CONVERSION_DISTANCE

def mass_to_real(mass: float) -> float:
    if mass <= 0:
        raise ValueError("Mass must be greater than 0")
    
    return EARTH_CONVERSION_MASS * mass

def velocity_to_real(velocity: float) -> float:
    return EARTH_CONVERSION_VELOCITY * velocity

def distance_to_real(distance: float) -> float:
    if distance <= 0:
        raise ValueError("Distance must be greater than 0")

    return EARTH_CONVERSION_DISTANCE * distance

def convert_real_to_sim(config: SimulationConfig) -> SimulationConfig:

    earth_mass_sim = mass_to_sim(config.earth_mass)
    rocket_mass_sim = mass_to_sim(config.rocket_mass)
    rocket_velocity_sim = velocity_to_sim(config.rocket_vx)

    if config.num_bodies == 3 and (config.moon_mass is not None and config.moon_vx is not None):
        moon_mass_sim = mass_to_sim(config.moon_mass)
        moon_velocity_sim = velocity_to_sim(config.moon_vx)

        simulation_config = SimulationConfig(num_bodies=config.num_bodies, 
                                             earth_mass=earth_mass_sim,
                                             rocket_mass=rocket_mass_sim,
                                             rocket_vx=rocket_velocity_sim,
                                             moon_mass=moon_mass_sim,
                                             moon_vx=moon_velocity_sim)

        return simulation_config
    else:
        simulation_config = SimulationConfig(num_bodies=config.num_bodies, 
                                             earth_mass=earth_mass_sim,
                                             rocket_mass=rocket_mass_sim,
                                             rocket_vx=rocket_velocity_sim,
                                             moon_mass=None,
                                             moon_vx=None)

        return simulation_config