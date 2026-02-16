import pygame
import random
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS, ASTEROID_SPLIT_AMOUNT
from circleshape import CircleShape
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        for i in range(0, ASTEROID_SPLIT_AMOUNT):
            ast = Asteroid(self.position[0], self.position[1], self.radius - ASTEROID_MIN_RADIUS)
            ast.velocity = self.velocity.rotate(random.uniform(-50, 50)) * 1.2
