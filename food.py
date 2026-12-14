"""Food sprites available for use in the simulation."""

import pygame


class Food(pygame.sprite.Sprite):
    def __init__(self, type, position, energy, radius):
        super().__init__()
        self.type = type
        self.position = pygame.Vector2(position)
        self.energy = energy
        self.radius = radius
        self.image = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(self.image, "green", (radius, radius), radius)
        self.rect = self.image.get_rect(center=self.position)

    def update(self, dt=1 / 60):
        self.rect.center = (round(self.position.x), round(self.position.y))

# Preserve the original name for existing callers.
edible = Food
