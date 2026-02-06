import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


class GameState():
    def __init__(self):
        self.game_over = False
        self.score = 0


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    game_state = GameState()
    pygame.init()
    pygame.font.init()
    pygame.mixer.init()

    assert (pygame.mixer.get_init())

    font_game_over = pygame.font.Font(pygame.font.get_default_font(), 50)
    font_score = pygame.font.Font(pygame.font.get_default_font(), 20)
    game_over = font_game_over.render("Game Over", True, "white")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)

    player = Player(SCREEN_WIDTH / 2.0, SCREEN_HEIGHT / 2.0)
    asteroid_field = AsteroidField()

    clock = pygame.time.Clock()
    dt = 0

    while True:
        log_state()
        keys = pygame.key.get_pressed()

        if keys[pygame.K_ESCAPE]:
            sys.exit(0)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        score_text = f"Score: {game_state.score}"
        score = font_score.render(score_text, True, "white")
        screen.blit(score, (100, 100))

        # Game over logic
        if game_state.game_over:
            screen.blit(game_over, (SCREEN_HEIGHT / 2, SCREEN_HEIGHT / 2))

            if keys[pygame.K_SPACE]:
                player = Player(SCREEN_WIDTH / 2.0, SCREEN_HEIGHT / 2.0)
                game_state.game_over = False
                for a in asteroids:
                    a.kill()

        updatable.update(dt)

        for a in asteroids:
            if a.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                player.kill()
                game_state.game_over = True
                game_state.score = 0

        for a in asteroids:
            for s in shots:
                if a.collides_with(s):
                    log_event("asteroid_shot")
                    a.split()
                    s.kill()
                    game_state.score += 10

        for d in drawable:
            d.draw(screen)

        pygame.display.flip()

        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
