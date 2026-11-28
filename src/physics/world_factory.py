from .simulation_config import SimulationConfig
from .physics_world import PhysicsWorld
from .physical_body import PhysicalBody
from .vector_2d import Vector2D
from .constants import (EARTH_RADIUS, EARTH_POSITION, EARTH_VELOCITY, EARTH_ACCELERATION,
                        ROCKET_RADIUS, ROCKET_POSITION, ROCKET_VELOCITY, ROCKET_ACCELERATION,
                        MOON_RADIUS, MOON_POSITION, MOON_VELOCITY, MOON_ACCELERATION)

class WorldFactory:

    @staticmethod
    def create_world(world_config: SimulationConfig) -> PhysicsWorld:
        earth = WorldFactory._create_earth(world_config.earth_mass)
        rocket = WorldFactory._create_rocket(world_config.rocket_mass, world_config.rocket_vx)
        
        if world_config.num_bodies == 3:

            if world_config.moon_mass is None or world_config.moon_vx is None:
                raise ValueError("Moon must have mass greater than 0 and horizontal velocity not equal to none")
            
            moon = WorldFactory._create_moon(world_config.moon_mass, world_config.moon_vx)
            return PhysicsWorld([earth, rocket, moon])
        
        return PhysicsWorld([earth, rocket])

    @staticmethod
    def _create_earth(earth_mass: float) -> PhysicalBody:
        earth_position = Vector2D(EARTH_POSITION[0], EARTH_POSITION[1])
        earth_velocity = Vector2D(EARTH_VELOCITY[0], EARTH_VELOCITY[1])
        earth_acceleration = Vector2D(EARTH_ACCELERATION[0], EARTH_ACCELERATION[1])

        return PhysicalBody(earth_mass, EARTH_RADIUS, earth_position, earth_velocity, earth_acceleration)

    @staticmethod
    def _create_rocket(rocket_mass: float, rocket_velocity_x: float) -> PhysicalBody:
        rocket_position = Vector2D(ROCKET_POSITION[0], ROCKET_POSITION[1])
        rocket_velocity = Vector2D(rocket_velocity_x, ROCKET_VELOCITY[1])
        rocket_acceleration = Vector2D(ROCKET_ACCELERATION[0], ROCKET_ACCELERATION[1])

        return PhysicalBody(rocket_mass, ROCKET_RADIUS, rocket_position, rocket_velocity, rocket_acceleration)

    @staticmethod
    def _create_moon(moon_mass: float, moon_velocity_x: float) -> PhysicalBody:
        moon_position = Vector2D(MOON_POSITION[0], MOON_POSITION[1])
        moon_velocity = Vector2D(moon_velocity_x, MOON_VELOCITY[1])
        moon_acceleration = Vector2D(MOON_ACCELERATION[0], MOON_ACCELERATION[1])

        return PhysicalBody(moon_mass, MOON_RADIUS, moon_position, moon_velocity, moon_acceleration)
        