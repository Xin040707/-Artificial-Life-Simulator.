"""Creature sprites and movement within the simulation world."""

import random
import pygame
from brain import Brain 
from food import Food
import numpy as np
import copy

class Creature(pygame.sprite.Sprite):
    def __init__(self, width, height):
        super().__init__()
        self.width = width
        self.height = height
        self.position = pygame.Vector2(random.randrange(width), random.randrange(height))
        self.direction = pygame.Vector2(1, 0).rotate(random.uniform(0, 360))
        self.speed = 1  # Pixels per second.
        self.radius = 5
        self.energy = 100
        self.image = pygame.Surface((10, 10), pygame.SRCALPHA)
        pygame.draw.circle(self.image, "cyan", (5, 5), 5)
        self.rect = self.image.get_rect(center=self.position)

        #   
        self.brain = Brain()

    def nearest_food(self,foods):
        energy = max(0, min(self.energy / 100, 1))

        if not foods:
            return [0, 0, energy]

        nearest = min(
            foods,
            key=lambda f: self.position.distance_squared_to(f.position)
        )

        dx = (nearest.position.x - self.position.x) / self.width
        dy = (nearest.position.y - self.position.y) / self.height

        return [dx, dy, energy]

    def can_reproduce(self):
        return self.energy > 150
    
    def reproduce(self):
        self.energy -= 75
        child = Creature(self.width,self.height)
        child.position = copy.deepcopy(self.position)
        child.brain = self.brain.reproduce()

        child.add(*self.groups())
        return child

            

    def on_collision(self, other):
        """Eat food on contact; ignore other kinds of sprite for now."""
        if isinstance(other, Food) and other.alive():
            self.energy += other.energy
            other.kill()

    def update(self, foods):
        #enery mechanic
        self.energy -= 0.02
        if self.energy <= 0:
            self.kill()

        #reproduce 
        if self.can_reproduce():
            self.reproduce()
            
        #thinking here
        input = self.nearest_food(foods)
        output = self.brain.think(input)

        self.direction = pygame.Vector2(
            float(output[0]),
            float(output[1])
        )

        if self.direction.length_squared() > 0.000001:
            self.direction.normalize_ip()

        #moving machanic
        self.position += self.direction * self.speed
        self.position.x %= self.width
        self.position.y %= self.height
        self.rect.center = (round(self.position.x), round(self.position.y))

