from constants import *
import pygame
from circleshape import CircleShape
import random
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    def draw(self, screen):
        center = (int(self.position.x), int(self.position.y))
        radius = int(self.radius)
        pygame.draw.circle(screen, "white", center, radius, 2)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
            return
        self.kill()
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        angle = random.uniform(20, 50)
        v1 = self.velocity.rotate(-angle)
        v2 = self.velocity.rotate(angle)

        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a2 = Asteroid(self.position.x, self.position.y, new_radius)

        a1.velocity = v1 * 1.2
        a2.velocity = v2 * 1.2
