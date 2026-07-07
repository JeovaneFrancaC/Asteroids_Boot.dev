from ast import While
from tokenize import group
from turtle import Pen
from asteroid import *

import pygame
import sys
import random

from circleshape import *
from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import *
from asteroidfield import AsteroidField
from shot import Shot
from constants import ASTEROID_MIN_RADIUS

def main():
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    pygame.init()

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    move = pygame.sprite.Group()


    Player.containers = (updatable, drawable, move)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable, )
    Shot.containers = (shots, updatable, drawable)

    player = Player(x, y)
    asteroidfield = AsteroidField()
    
    tempo = pygame.time.Clock()
    dt = 0.0



    # Player.containers = (updatable, drawable)

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill((0, 0, 0))
        for thing in updatable:
            thing.update(dt)
        # updatable.update(dt)

        for thing in asteroids:
            if thing.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for sht in shots:
                if thing.collides_with(sht):
                   thing.split()
                   sht.kill()

                    

        for thing in drawable:
            thing.draw(screen)
        # player.move(dt)
        # player.draw(screen)
        for thing in move:
            thing.move(dt)



        pygame.display.flip()
        dt = tempo.tick(60) / 1000


if __name__ == "__main__":
    main()
