import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH, PLAYER_RADIUS
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
import sys
from shot import Shot

def main():
    print("Starting Asteroids with pygame version: 2.6.1")
    print("Screen height: " + str(SCREEN_HEIGHT))
    print("Screen width: " + str(SCREEN_WIDTH))

    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0

    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (drawable, updatable)
    Asteroid.containers = (asteroids, drawable, updatable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)
    
    
    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
    
        screen.fill("black")

        updatable.update(dt)

        for asteroid in asteroids:
            if asteroid.colision(player):
                print("Game over!")
                log_event("player_hit")
                sys.exit()
            
            for shot in shots:
                if asteroid.colision(shot):
                    shot.kill()
                    asteroid.split()
                    log_event("asteroid_shot")


        for draws in drawable:
            draws.draw(screen)


        pygame.display.flip()
        dt = (clock.tick(60) / 1000)



if __name__ == "__main__":
    main()