import pygame, player, asteroid, asteroidfield, shot
from constants import *


def main():
    pygame.init()
    
    updatables = pygame.sprite.Group()
    drawables = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    player.Player.containers = (updatables, drawables)
    asteroid.Asteroid.containers = (updatables, drawables, asteroids)
    asteroidfield.AsteroidField.containers = (updatables)
    shot.Shot.containers = (shots,drawables,updatables)

    asteroid_f = asteroidfield.AsteroidField()
    player1 = player.Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, 20)

    Clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        for object in drawables:
            object.draw(screen)

        updatables.update(dt)

        for object in asteroids:
            if object.collision(player1):
                print("Game over!")
                exit()
            for object2 in shots:
                if object.collision(object2):
                    object.split()
                    object2.kill()

        pygame.display.flip()

        dt = Clock.tick(60) / 1000
    


if __name__ == "__main__":
    main()
