import pygame

class SpriteCircle(pygame.sprite.Sprite):
    def __init__(self, image_path, body, camera, min_pixels=2):
        super().__init__()
        self.body = body
        self.min_pixels = min_pixels

        raw_image = pygame.image.load(image_path).convert_alpha()
        self.original_image = raw_image.subsurface(
            raw_image.get_bounding_rect()
        ).copy()

        original_width, original_height = self.original_image.get_size()
        self.aspect_ratio = original_width / original_height

        self.resize(camera)

    def resize(self, camera):
        target_height = camera.scale_length(
            self.body.radius * 2, self.min_pixels
        )
        target_width = max(1, int(target_height * self.aspect_ratio))

        self.image = pygame.transform.smoothscale(
            self.original_image, (target_width, target_height)
        )
        self.rect = self.image.get_rect(
            center=camera.world_to_screen(self.body.position)
        )

    def update(self, camera):
        self.rect.center = camera.world_to_screen(self.body.position)