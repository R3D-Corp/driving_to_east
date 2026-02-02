import config
import pygame.transform
import pygame.image
def get_way_position(way):
    return way * config.LARGEUR_VOIE + (config.LARGEUR_VOIE - 60) // 2

projectiles = []

class Projectile:
    def __init__(self, x,y, v_x, v_y, a_x, a_y, color, size,):
        self.position = (x,y)
        self.velocity = (v_x, v_y)
        self.acceleration = (a_x, a_y)
        self.color = color
        self.size = size
        projectiles.append(self)

    def __del__(self):
        projectiles.remove(self)

    def move(self):
        self.position = (self.position[0] + self.velocity[0], self.position[1] + self.velocity[1])

    def draw(self, screen):
        rect = pygame.Rect(self.position[0], self.position[1], self.size[0], self.size[1])
        screen.fill(self.color, rect)

    def update(self, screen):
        self.velocity = (self.velocity[0] + self.acceleration[0], self.velocity[1] + self.acceleration[1])
        self.move()
        self.draw(screen)

class Item:

    def __init__(self, way, y, sprite, cb):
        self.x = get_way_position(way)
        self.sprite = sprite