from src.gui.config_menu import ConfigMenu
from src.gui.window_maker import window_maker
from src.physics.unit_conversion import convert_real_to_sim
from src.physics.world_factory import WorldFactory

config_menu = ConfigMenu()
real_config = config_menu.run()

if real_config is not None:
    sim_config = convert_real_to_sim(real_config)
    world = WorldFactory.create_world(sim_config)
    window_maker(world=world, dt=1)