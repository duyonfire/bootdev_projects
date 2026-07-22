import pygame
from logger import *
from constants import *
from player import Player
from asteroidfield import *
from shot import *
import sys

def main():
	print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
	print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	clock = pygame.time.Clock()
	dt = 0.0

	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()

	Player.containers = (updatable, drawable)
	Asteroid.containers = (asteroids, updatable, drawable)
	AsteroidField.containers = updatable
	Shot.containers = (updatable, drawable, shots)
	player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
	asteroid = AsteroidField()

	while True:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		screen.fill("black")
		dt = clock.tick(60) / 1000
		updatable.update(dt)
		for i in asteroids:
			if player.collides_with(i):
				log_event("player_hit")
				print("Game over!")
				sys.exit()
			for j in shots:
				if i.collides_with(j):
					log_event("asteroid_shot")
					j.kill()
					i.split()

		for i in drawable:
			i.draw(screen)
		pygame.display.flip()

if __name__ == "__main__":
    main()
