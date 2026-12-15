import pygame, sys, random
from pygame.locals import*
import scor

ROWS = 25
COLLUMS = ROWS
TILE_SIZE = ROWS                        #Dimensiunea patratului
GAME_WNDOW_WIDTH = TILE_SIZE * COLLUMS  #Latime display_window
GAME_WINDOW_HEIGHT = TILE_SIZE * ROWS   #Inaltime display_window

pygame.init()                                                                    #initialize the game
Green = (0,255,0)
display_window = pygame.display.set_mode((GAME_WNDOW_WIDTH, GAME_WINDOW_HEIGHT)) #stabilirea dimensiunilor ferestrei
pygame.display.set_caption('SNAKE_PyGAME')                                       # numele game_window

def get_random(limit):             #functie ce intaorce un numar random * dimensiunea ferestrei
    return random.randint(0,limit-1) * TILE_SIZE

food = pygame.Rect(get_random(COLLUMS), get_random(ROWS), TILE_SIZE, TILE_SIZE)         # dam marului o pozitie random si dimensiunea
snake = [] #sarpele este o lista
snake.append(pygame.Rect(get_random(COLLUMS), get_random(ROWS), TILE_SIZE, TILE_SIZE)) # capul sarpelui , pozitia random si dimensiunea
snake_velocity = (0,0)


class FPS_Counter:                                                                      #definirea clasei FPS
    def __init__(self):                                                                 #folosim self pt constructor deoarece obiectul este construit de utilizator, in python n am constuctor, obiect folosit pt stabilirea caracteristicilor
        self.clock = pygame.time.Clock()                                                # self leaga variabila clock de clasa pt a putea fi folosit de catre urmatorul obiect in cadrul aceleiasi clase, practic self face ca variabila sa aiba durata de viata si in exteriorul obiectului
        self.font = pygame.font.SysFont("Verdana",10)                                   # atribuim un font textului ce reprezinta FPS si dimensiunea 20
        self.text = self.font.render(str(self.clock.get_fps()), True, Green)            # afisam FPS ul ca text verde  
    
    def render(self, display):                                                          # obiect folosit pentru afisarea 
        self.text = self.font.render(str(round(self.clock.get_fps(),2)), True, Green)   #afisam FPS ca text verde cu 2 zecimale
        display.blit(self.text, (0,0))                                                  #stabilim pozitia textului FPS 

clock_fps = FPS_Counter()            #creeaza clasa FPS
while True:                          #Bucla infinita, codul din interiorul jocului se repeta de ff multe ori pe secunda
    for event in pygame.event.get(): #verifica toate evenimentele (actiunile) care s a intamplat din ultimul cadru(click uri, apasari de taste)
        if event.type == QUIT:       #Verifica daca playerul a apasat pe butonul X
         pygame.quit()               #elibereaza toate modulele PyGame din memorie
         sys.exit()                  #inchide jocul (programul python)

        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_ESCAPE, pygame.K_e):  
                scor.afiseaza_pe_ecran(display_window)
                print(scor.obtine_mesaj_final())
                if event.key == pygame.K_e:
                   if scor.afiseaza_pe_ecran(display_window):
                     # Resetam pozitia sarpelui, viteza si marul pentru o partida noua
                      snake = [pygame.Rect(get_random(COLLUMS), get_random(ROWS), TILE_SIZE, TILE_SIZE)]
                      snake_velocity = (0, 0)
                      food = pygame.Rect(get_random(COLLUMS), get_random(ROWS), TILE_SIZE, TILE_SIZE)
                      pygame.event.clear()
            if event.key in (pygame.K_UP, pygame.K_w): # daca apasam page_up sau w
                snake_velocity = (0, -TILE_SIZE)       # sarpele se misca in sus
            elif event.key in (pygame.K_DOWN, pygame.K_s):
                 snake_velocity = (0, TILE_SIZE)      # sarpele se duce in jos
            elif event.key in (pygame.K_LEFT, pygame.K_a):
                 snake_velocity = (-TILE_SIZE, 0)     # sarpele schimba directia in stanga
            elif event.key in (pygame.K_RIGHT, pygame.K_d):
                 snake_velocity = (TILE_SIZE, 0)      # sarpele schimba directia in dreapta

 
    #Deplasarea sarpelui
    snake[0].move_ip(snake_velocity)

    if snake[0].colliderect(food):
        scor.mar_mancat()
        food.topleft = (get_random(COLLUMS), get_random(ROWS))
     
    #Desenare obiecte 
    display_window.fill("black")
    pygame.draw.rect(display_window, "red", food) # desenam marul
    for snake_part in snake:                      # pt fiecare componenta a sarpelui
        pygame.draw.rect(display_window, "green", snake_part) #desenam componenta

    
  
    pygame.display.update()          #dupa ce ecranul a fost sters (afisat culoarea neagra pe tot ecranul) actualizam ecranul cu urmatoarele cadre
    clock_fps.clock.tick(10)         #setam limita cadrelor pe secunda la 60