from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS, SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_event
from utils import boundsCheck
import pygame
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.radius = radius
        self.screen_width = SCREEN_WIDTH / 2
        self.screen_height = SCREEN_HEIGHT / 2

    def draw(self, screen):
        self.screen_width = screen.get_width()
        self.screen_height = screen.get_height()
        pygame.draw.circle(screen, "white", self.position,
                           self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

        boundsCheck(self)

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
