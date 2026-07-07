from circleshape import CircleShape
import pygame
from constants import *
import random
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float):
        super(). __init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "White", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()
       
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        vetor1 = self.velocity.rotate(angle)
        vetor2 = self.velocity.rotate(-angle)

        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)

        asteroid1.velocity = vetor1 * 1.2
        asteroid2.velocity = vetor2 * 1.2