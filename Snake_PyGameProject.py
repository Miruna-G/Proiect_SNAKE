import pygame, sys, random
from pygame.locals import *
import scor  
import meniu

ROWS = 30
COLLUMS = 30
TILE_SIZE = 20                  # Dimensiunea patratului
GAME_WNDOW_WIDTH = COLLUMS * TILE_SIZE # Latime display_window (1250)
GAME_WINDOW_HEIGHT = ROWS * TILE_SIZE  # Inaltime display_window (625)

pygame.init()  
game_font = pygame.font.Font("BubbleBoomRegular-e96nn.ttf", 22)                                                                  # initializam jocul
Green = (0, 255, 0)
INALTIME_SCOR = 40

display_window = pygame.display.set_mode(
    (GAME_WNDOW_WIDTH, GAME_WINDOW_HEIGHT + INALTIME_SCOR)
)
tabla = pygame.Surface((GAME_WNDOW_WIDTH, GAME_WINDOW_HEIGHT))
pygame.display.set_caption('SNAKE_PyGAME')                                       # numele game_window

def get_random(limit):             # functie ce intoarce un numar random * dimensiunea ferestrei
    return random.randint(0, limit - 1) * TILE_SIZE

MAX_COLS = GAME_WNDOW_WIDTH // TILE_SIZE
MAX_ROWS = GAME_WINDOW_HEIGHT // TILE_SIZE

food = pygame.Rect(get_random(MAX_COLS), get_random(MAX_ROWS), TILE_SIZE, TILE_SIZE)
food2 = pygame.Rect(get_random(MAX_COLS), get_random(MAX_ROWS), TILE_SIZE, TILE_SIZE)
snake = [] # sarpele este o lista
snake.append(pygame.Rect(get_random(MAX_COLS), get_random(MAX_ROWS), TILE_SIZE, TILE_SIZE))
snake_velocity = (0, 0)

class FPS_Counter:
    def __init__(self):  # Reparat: erau puse cu un singur underscore (_init_)
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Verdana", 10)
        self.text = self.font.render(str(self.clock.get_fps()), True, Green)
    
    def render(self, display):
        self.text = self.font.render(str(round(self.clock.get_fps(), 2)), True, Green)
        display.blit(self.text, (0, 0))

def reseteaza_jocul():
    global snake, snake_velocity, food, food2
    snake = [pygame.Rect(get_random(MAX_COLS), get_random(MAX_ROWS), TILE_SIZE, TILE_SIZE)]
    snake_velocity = (0, 0)
    food = pygame.Rect(get_random(MAX_COLS), get_random(MAX_ROWS), TILE_SIZE, TILE_SIZE)
    food2 = pygame.Rect(get_random(MAX_COLS), get_random(MAX_ROWS), TILE_SIZE, TILE_SIZE)
    pygame.event.clear()

clock_fps = FPS_Counter()
culoare_aleasa = meniu.afiseaza_meniu(display_window)
culoare_sarpe_rgb = meniu.obtine_rgb_culoare(culoare_aleasa)
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_e: 
                if scor.afiseaza_pe_ecran(display_window):
                    reseteaza_jocul()
            elif event.key in (pygame.K_UP, pygame.K_w):
                snake_velocity = (0, -TILE_SIZE)
            elif event.key in (pygame.K_DOWN, pygame.K_s):
                snake_velocity = (0, TILE_SIZE)
            elif event.key in (pygame.K_LEFT, pygame.K_a):
                snake_velocity = (-TILE_SIZE, 0)
            elif event.key in (pygame.K_RIGHT, pygame.K_d):
                snake_velocity = (TILE_SIZE, 0)

    # Deplasarea sarpelui
    for i in range(len(snake) - 1, 0, -1):
        snake[i] = snake[i - 1].copy()
    snake[0].move_ip(snake_velocity)
           

    if snake[0].center == food.center:
        scor.mar_mancat()  
        snake.append(pygame.Rect(-100, -100, TILE_SIZE, TILE_SIZE))
        food = pygame.Rect(get_random(MAX_COLS), get_random(MAX_ROWS), TILE_SIZE, TILE_SIZE)

    if snake[0].center == food2.center:
        scor.mar_mancat2() 
        snake.append(pygame.Rect(-100, -100, TILE_SIZE, TILE_SIZE))
        snake.append(pygame.Rect(-100, -100, TILE_SIZE, TILE_SIZE))
        food2 = pygame.Rect(get_random(MAX_COLS), get_random(MAX_ROWS), TILE_SIZE, TILE_SIZE)

    #aici daca sarpele se loveste de corpul sau, jocul se reseteaza
    hit_self = any(snake[0].center == part.center for part in snake[1:])
    if hit_self:
        if scor.afiseaza_pe_ecran(display_window):  
            reseteaza_jocul()

    
    if not tabla.get_rect().contains(snake[0]):
        if scor.afiseaza_pe_ecran(display_window):  
            reseteaza_jocul()

    # Desenare obiecte 
    display_window.fill((25, 25, 25))
    tabla.fill("black")
    pygame.draw.rect(tabla, "blue", food2, border_radius=8)
    pygame.draw.rect(tabla, "red", food, border_radius=8)
    for snake_part in snake:
        pygame.draw.rect(tabla, culoare_sarpe_rgb, snake_part, border_radius=5)
    display_window.blit(tabla, (0, INALTIME_SCOR))
    scor.deseneaza_scor(display_window, game_font)
    pygame.display.update()
    clock_fps.clock.tick(10)