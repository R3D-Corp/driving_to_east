import pygame
from Enemy import *
from Player import Player
from utils import Projectile # to delete
from collision_handler import handler_collisions
from Hud import Hud
import config
pygame.init()

# --- Configuration ---
screen = pygame.display.set_mode((config.screen_width, config.screen_height))
pygame.display.set_caption("Endless Runner")
player = Player(screen)
hud = Hud(screen, player)

# --- Horloge ---
clock = pygame.time.Clock()
FPS = 60

# --- Chargement des images ---
player_image = pygame.image.load("src/player.png.png")
player_image = pygame.transform.scale(player_image, (60, 120))
# --- Défilement du fond ---
bg_y1 = 0
bg_y2 = -600
bg_scroll_speed = 5

# --- Police ---
font = pygame.font.Font("Morning Bright.otf", 40)
crash_font = pygame.font.Font("Morning Bright.otf", 70)

# --- Réinitialisation du jeu ---
state = "jeu"
score = 0
last_score_time = 0
def reset_game():
    enemies.clear()
    player.pv = config.PLAYER_PV
    return {
        "etat": "jeu",
        "score": 0,
        "last_score_time": pygame.time.get_ticks()
    }
jeu = reset_game()
spawn_delay = 0

# event

# --- Boucle principale ---

projectile = Projectile(player.x, player.y, 0, -5, 0, 0, (255, 255, 0), (30, 30))
running = True

def on_player_colision():

    if player.drifting: return

    player.pv -= 1
    if player.pv == 0:
        jeu["etat"] = "crash"
        player.pv = 0

Event.on_event("onPlayerColision", on_player_colision)

while running:
    screen.fill(config.WHITE)
    keys = pygame.key.get_pressed()
    player.drifting = keys[pygame.K_SPACE]

    for key in keys:
        x=0
        Event.emit_event("onKeyDown", key)

    projectile.update(screen)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if jeu["etat"] == "jeu":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and player.way > 0:
                    player.way -= 1
                elif event.key == pygame.K_RIGHT and player.way < config.NB_VOIES - 1:
                    player.way += 1

        elif jeu["etat"] == "crash":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    jeu = reset_game()
                    bg_y1 = 0
                    bg_y2 = -600
                elif event.key == pygame.K_ESCAPE:
                    running = False


    # LOGIQUE DU JEU
    if jeu["etat"] == "jeu":
        handler_collisions(player, enemies, [])
        player_rect = player.get_rect()
        screen.fill(config.BLACK, player.get_rect())
        player.update()
        hud.update()
        # function herited from the Enemy.py file.
        try_enemy_spawn(pygame.time.get_ticks(), screen, generate_enemy)
        update_enemies()

        # Score automatique toutes les 0.1 secondes
        if pygame.time.get_ticks() - jeu["last_score_time"] > 100:
            jeu["score"] = round(jeu["score"] + 0.1, 1)
            jeu["last_score_time"] = pygame.time.get_ticks()

    # AFFICHAGE
    score_text = font.render(f"Score: {jeu['score']}", True, config.BLACK)
    screen.blit(score_text, (10, 10))

    if jeu["etat"] == "crash":
        overlay = pygame.Surface((config.screen_width, config.screen_height))
        overlay.set_alpha(200)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        crash_text = crash_font.render("💥 CRASH ! 💥", True, config.RED)
        screen.blit(crash_text, ((config.screen_width - crash_text.get_width()) // 2, 200))

        score_display = font.render(f"Score: {jeu['score']}", True, config.WHITE)
        screen.blit(score_display, ((config.screen_width - score_display.get_width()) // 2, 300))

        restart_text = font.render("Appuie sur R pour rejouer", True, config.WHITE)
        screen.blit(restart_text, ((config.screen_width - restart_text.get_width()) // 2, 360))

        quit_text = font.render("ECHAP pour quitter", True, config.WHITE)
        screen.blit(quit_text, ((config.screen_width - quit_text.get_width()) // 2, 410))

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()




