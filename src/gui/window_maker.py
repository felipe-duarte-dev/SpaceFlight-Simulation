import pygame
from .classes.camera import Camera
from .classes.sprite_circle import SpriteCircle
from ..physics.physics_world import PhysicsWorld


def window_maker(world: PhysicsWorld, dt: float = 1) -> None:
    pygame.init()

    screen_info = pygame.display.Info()
    HEIGHT = screen_info.current_h
    WIDTH = screen_info.current_w

    window = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("SpaceFlight Simulation")
    clock = pygame.time.Clock()

    audio_loaded = False
    is_muted = False
    try:
        pygame.mixer.music.load("src/gui/assets/sounds/ObservingTheStar.ogg")
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(loops=-1, fade_ms=2000)
        audio_loaded = True
    except (pygame.error, FileNotFoundError) as error:
        print(f"Audio unavailable: {error}")

    camera = Camera(WIDTH, HEIGHT, 20.0)

    try:
        background = pygame.image.load("src/gui/assets/sprites/Space_Background.png").convert()
        background = pygame.transform.scale(background, (WIDTH, HEIGHT))

        earth_sprite = SpriteCircle(
            "src/gui/assets/sprites/Earth.png", world.bodies[0], camera
        )
        satellite_sprite = SpriteCircle(
            "src/gui/assets/sprites/Satellite.png",
            world.bodies[1],
            camera,
            min_pixels=12,
        )

        sprites_group = pygame.sprite.Group(earth_sprite, satellite_sprite)
        if len(world.bodies) > 2:     
            moon_sprite = SpriteCircle(
                "src/gui/assets/sprites/Moon.png",
                world.bodies[2],
                camera
            )

            sprites_group.add(moon_sprite)
    except (pygame.error, FileNotFoundError) as error:
        print(f"Asset not found: {error}")
        if audio_loaded:
            pygame.mixer.music.stop()
        pygame.quit()
        return
    
    running = True

    while running:
        zoom_changed = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_m and audio_loaded:
                    is_muted = not is_muted
                    if is_muted:
                        pygame.mixer.music.pause()
                    else:
                        pygame.mixer.music.unpause()
                elif event.key in (pygame.K_PLUS, pygame.K_EQUALS, pygame.K_KP_PLUS):
                    zoom_changed = camera.zoom_in() or zoom_changed
                elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    zoom_changed = camera.zoom_out() or zoom_changed

            if event.type == pygame.MOUSEWHEEL:
                if event.y > 0:
                    zoom_changed = camera.zoom_in() or zoom_changed
                elif event.y < 0:
                    zoom_changed = camera.zoom_out() or zoom_changed

        world.update_world(dt)

        if zoom_changed:
            for sprite in sprites_group:
                sprite.resize(camera)

        sprites_group.update(camera)

        window.blit(background, (0, 0))
        sprites_group.draw(window)

        pygame.display.flip()
        clock.tick(60)

    if audio_loaded:
        pygame.mixer.music.stop()
    pygame.quit()