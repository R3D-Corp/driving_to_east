import pygame.transform
import pygame.image
import config
import Event
from utils import get_way_position
import Enemy


player_image = pygame.transform.scale(pygame.image.load("src/player.png.png"), config.PLAYER_SIZE)
player_image_rotated = pygame.transform.rotate(player_image, config.ON_DRIFT_ROTATION)
player_rect = player_image.get_rect(center=config.PLAYER_SPRITE_CENTER)




class Player:
    def __init__(self, screen):
        self.y = 460
        self.pv = config.PLAYER_PV
        self.way = config.START_WAY
        self.x = get_way_position(self.way)
        self.screen = screen
        self.drifting = False
        self.ammunation = 5

        Event.on_event("onKeyDown", self.keyPressed)


    def update(self):
        self.x = get_way_position(self.way)
        if not self.drifting:
            self.screen.blit(player_image, (self.x, self.y))
        else:
            self.screen.blit(player_image_rotated, (self.x, self.y))

    def get_rect(self):
        if self.drifting:
            return pygame.Rect(self.x, self.y, config.PLAYER_SIZE[1], config.PLAYER_SIZE[0])
        return pygame.Rect(self.x, self.y, config.PLAYER_SIZE[0], config.PLAYER_SIZE[1])

    def on_hit(self, other):
        if isinstance(other, Enemy.Enemy):
            return 0
        return None

    def fire(self):
        if self.ammunation <= 0:
            print("no ammo")
            # to do, make a click sound
        elif self.ammunation > 0:
            return 0
        return None
    
    def keyPressed(key):
        if key == pygame.K_SPACE:
            print("test")
        

    
