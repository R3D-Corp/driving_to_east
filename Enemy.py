import pygame.image
import pygame.transform
import random
import config
import Event
from Player import Player
from utils import get_way_position

enemy_images = []
enemies = []

def update_enemies():
    # destroy enemies which go away.
    for e in enemies:
        if e.y > config.screen_height:
            enemies.remove(e)
        e.update()

def generate_enemy(screen):
    new_enemy_way = random.randint(0, config.NB_VOIES)
    new_enemy_position = get_way_position(new_enemy_way)
    new_enemy = Enemy(5, new_enemy_position, screen)
    enemies.append(new_enemy)

spawn_delay = 0
def try_enemy_spawn(current_time, screen, generate_enemy_callback):
    global spawn_delay
    if len(enemies) < config.MAX_ENEMIES:
        if current_time - spawn_delay > 500:
            generate_enemy_callback(screen)
            spawn_delay = current_time

for i in range(1, 4):
    img = pygame.image.load(f"src/enemy{i}.png.png")
    enemy_images.append(pygame.transform.scale(img, (60, 120)))

class Enemy:

    def __init__(self, speed, x, screen):
        self.x = x
        self.y = -150
        self.sprite = random.choice(enemy_images)
        self.speed = speed
        self.rect = pygame.Rect(self.x, self.y, 60, 120)
        self.screen = screen

    def move(self):
        self.y += self.speed

    def check_collision(self, player_rect):
        self.rect = pygame.Rect(self.x, self.y, 60, 120)
        return player_rect.colliderect(self.rect)

    def on_hit(self, other):
        if isinstance(other, Player):
            enemies.remove(self)

    def get_rect(self):
        return pygame.Rect(self.x, self.y, 60, 120)

    def draw(self):
        enemy_rect = self.get_rect()
        self.screen.blit(self.sprite, enemy_rect)

    def update(self):
        self.move()
        self.draw()

