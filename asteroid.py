import random
import pygame
from circleshape import CircleShape
from constants import *
from logger import log_state, log_event

class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x, y, radius)

	def draw(self, screen, color="white"):
		pygame.draw.circle(screen, color, self.position, self.radius, LINE_WIDTH)

	def update(self, dt):
		self.position += self.velocity * dt

	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		else:
			log_event("asteroid_split")
			angle = random.uniform(20, 50)
			new_vector_1 = self.velocity.rotate(angle)
			new_vector_2 = self.velocity.rotate(-angle)
			new_radius = self.radius - ASTEROID_MIN_RADIUS
			asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
			asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
			asteroid_1.velocity = new_vector_1 * 1.2
			asteroid_2.velocity = new_vector_2 * 1.2
