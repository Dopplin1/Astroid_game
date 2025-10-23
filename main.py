import pygame
from constants import * 
from circleshape import *
from asteroidfield import AsteroidField
from asteroid import Asteroid
from player import Player
import sys


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    clock = pygame.time.Clock()
    dt = 0
#set groups
    all_asteroids = pygame.sprite.Group()
    updateable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots_group = pygame.sprite.Group()

#set containers
    Asteroid.containers = (asteroids, updateable, drawable)
    Player.containers = (updateable, drawable)
    AsteroidField.containers = (updateable,)
    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, shots_group)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updateable.update(dt)

        #screens
        screen.fill("black")
        for sprite in drawable:
            sprite.draw(screen)


        for asteroid in asteroids:
            for shot in shots_group:
                if asteroid.collides_with(shot):
                    asteroid.split()
                    shot.kill()
            if player.collides_with(asteroid):
                print("Game over!")
                sys.exit()
        #handel shots
        shots_group.update(dt)
        for shot in shots_group:
            shot.draw(screen)
        
        #shot and asteroid collide
        
        
        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
