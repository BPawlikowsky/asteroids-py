from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS, PLAYER_MAX_SPEED, PLAYER_DRAG, SCREEN_HEIGHT, SCREEN_WIDTH
from shot import Shot
from utils import boundsCheck
import pygame
import numpy


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = 0
        self.acc = 0.0
        signal = [(20, 20), (40, 40), (80, 80), (200, 200), (255, 255),
                  (200, 200), (80, 80), (40, 40), (20, 20), (0, 0)] * 1105
        sound = pygame.sndarray.make_sound(
            numpy.array(signal, numpy.int16).reshape(-1, 2))
        self.sound = sound

        self.screen_width = SCREEN_WIDTH / 2
        self.screen_height = SCREEN_HEIGHT / 2

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(
            self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        self.screen_width = screen.get_width()
        self.screen_height = screen.get_height()
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt):
        if self.acc > 0:
            self.acc -= PLAYER_DRAG * dt
        self.move(dt)
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.acc += PLAYER_SPEED * dt
            if self.acc > PLAYER_MAX_SPEED:
                self.acc = PLAYER_MAX_SPEED
        if keys[pygame.K_s]:
            self.acc -= PLAYER_SPEED * dt
            if self.acc < 0:
                self.acc = 0
        if keys[pygame.K_SPACE]:
            if (self.cooldown <= 0):
                self.shoot()
                self.sound.play()
                self.cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

        if self.cooldown > 0:
            self.cooldown -= dt

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * self.acc * dt
        self.position += rotated_with_speed_vector

        width = self.screen_width
        height = self.screen_height

        boundsCheck(self)

    def shoot(self):
        shot = Shot(self.position[0], self.position[1], 2)
        unit = pygame.Vector2(0, 1)
        shot.velocity = unit.rotate(self.rotation) * PLAYER_SHOOT_SPEED
