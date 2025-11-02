import pygame #import pygame
from constants import * #import everything from constants.py
from player import Player
from asteroid import Asteroid
from asteroidfield import *


def main():
    pygame.init() #Initializes pygame

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    game_clock = pygame.time.Clock()
    dt = 0
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)

    player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)
    asteroidfield = AsteroidField()
 

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        updatable.update(dt)

        screen.fill((0, 0, 0))

        for player_sprite in drawable:
            player_sprite.draw(screen)

        pygame.display.flip()
        
        dt = game_clock.tick(60) / 1000


if __name__ == "__main__":
    main()