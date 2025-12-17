import pygame
import sys
from constants import SCREEN_WIDTH , SCREEN_HEIGHT
from logger import log_state , log_event
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot

pygame.init()

clock = pygame.time.Clock()



def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    dt = 0

    # Make groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    # Instantiate Player object BEFORE the game loop
    Player.containers = (updatable, drawable)
    player = Player(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)

    # Set up Asteroid class (but don't create any yet!)
    Asteroid.containers = (asteroids, updatable, drawable)

    # Instantiate empty asteroid field
    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()

    # Set up Shot class
    Shot.containers = (shots, updatable, drawable)

    # Core game loop
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)

        for asteroid in asteroids: 
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            # Shots destroying asteroids    
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()

        screen.fill("black", rect=None, special_flags=0)
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()

        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()


