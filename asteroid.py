from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import pygame
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.radius = radius

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position,
                           self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        match self.radius:
            case x if x <= ASTEROID_MIN_RADIUS:
                return
            case x if x > ASTEROID_MIN_RADIUS:
                log_event("asteroid_split")
                rand_angle = random.uniform(20, 50)
                new_vector_a1 = self.velocity.rotate(rand_angle)
                new_vector_a2 = self.velocity.rotate(-rand_angle)
                radius = self.radius - ASTEROID_MIN_RADIUS
                a1 = Asteroid(self.position.x, self.position.y, radius)
                a1.velocity = new_vector_a1 * 1.2
                a2 = Asteroid(self.position.x, self.position.y, radius)
                a2.velocity = new_vector_a2 * 1.2
            case x if x <= ASTEROID_MIN_RADIUS:
                return
