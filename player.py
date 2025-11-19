from constants import *
from circleshape import *
class Player(CircleShape):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self, self.containers)
        self.x = x
        self.y = y
        CircleShape(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.radius = PLAYER_RADIUS
        self.x = x
        self.y = y
        self.position = pygame.Vector2(self.x, self.y)
    
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    def draw(self, screen):
        Triangle = self.triangle()
        pygame.draw.polygon(screen, "white", Triangle, LINE_WIDTH)
    def rotate(self, dt):
        self.rotation += (PLAYER_TURN_SPEED * dt)
    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def update(self, dt):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            rotation2 = 0 - dt
            self.rotate(rotation2)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_s]:
            position2 = 0 - dt
            self.move(position2)
        if keys[pygame.K_w]:
            self.move(dt)
        
        