import pygame
from constants import SCREEN_WIDTH , SCREEN_HEIGHT
from logger import log_state
from player import Player


pygame.init()

clock = pygame.time.Clock()



def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    dt = 0

    # Make groups
    updateable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    
    # Instantiate Player object BEFORE the game loop
    Player.containers = (updateable, drawable)
    player = Player(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)

    # Core game loop
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updateable.update(dt)

        screen.fill("black", rect=None, special_flags=0)
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()

        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()


