"""Own the simulation's sprites and draw them together."""

import pygame
from creature import Creature
from food import Food
import random

creature_count = 30

class World:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.all_sprites = pygame.sprite.Group()
        # These groups let future simulation logic find specific kinds of sprite.
        
        #creature
        self.creatures = pygame.sprite.Group()
        #foods
        self.foods = pygame.sprite.Group()
        self.food_per_second = 10
        self.food_spawn_amount = 1
        self.food_spawn_timer = 0

    def spawn_creature(self):
        for _ in range(creature_count):
            self.add(Creature(self.width, self.height))

    def spawn_food(self):
        radius = 4
        position = (
            random.randint(radius, self.width - radius),
            random.randint(radius, self.height - radius),
        )
        self.add(Food("plant", position, energy=20, radius=radius))

    def add(self, sprite):
        """Register a sprite for rendering and any relevant simulation group."""
        self.all_sprites.add(sprite)
        if isinstance(sprite, Creature):
            self.creatures.add(sprite)
        elif isinstance(sprite, Food):
            self.foods.add(sprite)
        return sprite

    def update(self, dt):
        """Update every sprite once; dt is elapsed time in seconds."""
        self.creatures.update(self.foods)
        self.foods.update(dt)
        self.handle_collisions()

        #food spawning per sec
        self.food_spawn_timer += dt
        if self.food_spawn_timer >= self.food_per_second:
            for i in range(2):
                self.spawn_food()
            self.food_spawn_timer = 0


    def handle_collisions(self):
        """Dispatch food contacts, allowing each food to be eaten only once."""
        for creature in self.creatures:
            contacts = pygame.sprite.spritecollide(
                creature, self.foods, False, pygame.sprite.collide_circle
            )
            for foods in contacts:
                creature.on_collision(foods)

    def draw(self, surface):
        self.all_sprites.draw(surface)

    def remove(self, sprite):
        """Remove a sprite from all groups (for example, when food is eaten)."""
        sprite.kill()


    
