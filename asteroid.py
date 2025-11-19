from circleshape import *
from constants import *
import random
from logger import log_event
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.radius = radius
        self.position = pygame.Vector2(x, y)
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    def update(self, dt):
        self.position += (self.velocity * dt)
    def split(self):
        self.kill()
        if self.radius == ASTEROID_MIN_RADIUS:
            return()
        log_event("asteroid_split")
        direction = random.uniform(20,50)
        astroid1rotation = self.velocity.rotate(direction)
        astroid2rotation = self.velocity.rotate(0-direction)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        (x,y) = self.position
        asteroid1 = Asteroid(x, y, new_radius)
        asteroid1.velocity = astroid1rotation * 1.2
        asteroid2 = Asteroid(x, y, new_radius)
        asteroid2.velocity = astroid2rotation * 1.2
