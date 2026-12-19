import pygame
scor = 0

def reseteaza_scor():
    global scor
    scor = 0

def mar_mancat():
    global scor
    scor += 1

def mar_mancat2():
    global scor
    scor += 2

def deseneaza_scor(display_window, font):
    text_scor = f"Scorul tău: {scor}"
    imagine_scor = font.render(text_scor, True, (255, 255, 255))

    latime = display_window.get_width()
    pozitie = imagine_scor.get_rect(midtop=(latime // 2, 10))
    display_window.blit(imagine_scor, pozitie)

def obtine_mesaj_final():
    return f"Joc terminat! Scor final: {scor} puncte."

def afiseaza_pe_ecran(display_window):
    latime, inaltime = display_window.get_size()

    overlay = pygame.Surface((latime, inaltime), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 180))
    display_window.blit(overlay, (0, 0))

    font_mare = pygame.font.SysFont("Verdana", 22, bold=True)
    font_mic = pygame.font.SysFont("Verdana", 15)

    text_principal = font_mare.render(obtine_mesaj_final(), True, (255, 255, 255))
    text_secundar = font_mic.render("Apasa SPACE pentru a juca din nou", True, (0, 255, 0))

    display_window.blit(text_principal, text_principal.get_rect(center=(latime // 2, inaltime // 2 - 20)))
    display_window.blit(text_secundar, text_secundar.get_rect(center=(latime // 2, inaltime // 2 + 25)))

    
    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    reseteaza_scor()
                    pygame.event.clear()
                    return True  #aici arata ca resetam jocul
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
