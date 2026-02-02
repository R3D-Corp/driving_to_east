import pygame.transform
import pygame.image
import config

heart_image = pygame.image.load('src/heart.png.png')
heart_image = pygame.transform.scale(heart_image, (config.HEART_SIZE, config.HEART_SIZE))
class Hud:
    def __init__(self, screen, player):
        self.player = player
        self.screen = screen
    
    def update(self):
        for i in range(self.player.pv):
            x =  config.HEART_POS_X + ((config.HEART_SIZE // 4) * i) + i * 15
            self.screen.blit(heart_image, (x, config.HEART_POS_Y - config.HEART_SIZE//4))

    
    