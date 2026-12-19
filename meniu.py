import pygame
import sys

def afiseaza_meniu(display_window):
    latime, inaltime = display_window.get_size()
    clock = pygame.time.Clock()

    # Fonturi pentru meniu si panouri
    font_play = pygame.font.SysFont("Verdana", 46, bold=True)
    font_buton = pygame.font.SysFont("Verdana", 26, bold=True)
    font_mic = pygame.font.SysFont("Verdana", 15)
    font_titlu_panou = pygame.font.SysFont("Verdana", 30, bold=True)
    font_text_panou = pygame.font.SysFont("Verdana", 18)

    # Variabila care tine minte daca avem un panou deschis (None, "reguli" sau "skins")
    panou_deschis = None
    skin_curent = "verde"

    # --- PREGATIREA TEXTELOR SI A ZONELOR DE CLICK (RECT) ---
    # 1. Butonul PLAY mare si verde
    text_play = font_play.render("PLAY", True, (0, 255, 0))
    rect_play = text_play.get_rect(center=(latime // 2, inaltime // 2 - 120))

    # 2. Butonul Skins
    text_skins = font_buton.render("Skins", True, (255, 255, 255))
    rect_skins = text_skins.get_rect(center=(latime // 2, inaltime // 2 - 15))

    # 3. Textul mic imediat sub Skins
    text_skin_info = font_mic.render(f"Skin color: {skin_curent}", True, (180, 180, 180))
    rect_skin_info = text_skin_info.get_rect(center=(latime // 2, inaltime // 2 + 20))

    # 4. Butonul Reguli, mai jos
    text_reguli = font_buton.render("Reguli", True, (255, 255, 255))
    rect_reguli = text_reguli.get_rect(center=(latime // 2, inaltime // 2 + 100))

    # 5. Zona butonului Inapoi din interiorul panourilor
    text_inapoi = font_buton.render("Inapoi", True, (0, 255, 0))
    rect_inapoi = text_inapoi.get_rect(center=(latime // 2, inaltime // 2 + 115))

    # --- BUCLA MENIULUI ---
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Verificam click-urile de mouse
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pozitie_mouse = event.pos

                # Daca NU este niciun panou deschis, verificam butoanele din meniul principal
                if panou_deschis is None:
                    if rect_play.collidepoint(pozitie_mouse):
                        return skin_curent  # Iese din meniu si porneste jocul!
                    elif rect_skins.collidepoint(pozitie_mouse):
                        panou_deschis = "skins"
                    elif rect_reguli.collidepoint(pozitie_mouse):
                        panou_deschis = "reguli"

                # Daca UN panou este deschis, verificam DOAR butonul Inapoi (ca sa nu apesi PLAY prin el)
                else:
                    if rect_inapoi.collidepoint(pozitie_mouse):
                        panou_deschis = None

        # --- DESENARE MENIU PRINCIPAL ---
        display_window.fill((0, 0, 0))

        # Desenam butoanele principale (centrate pe orizontala la latime // 2)
        display_window.blit(text_play, rect_play)
        display_window.blit(text_skins, rect_skins)
        display_window.blit(text_skin_info, rect_skin_info)
        display_window.blit(text_reguli, rect_reguli)

        # --- DESENARE PANOU (DACA ESTE DESCHIS) ---
        if panou_deschis is not None:
            # Fundal semi-transparent peste meniu (ca la scor.py)
            overlay = pygame.Surface((latime, inaltime), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 200))
            display_window.blit(overlay, (0, 0))

            # Cutia (dreptunghiul) panoului din mijloc
            panou_latime = 560
            panou_inaltime = 320
            panou_rect = pygame.Rect(0, 0, panou_latime, panou_inaltime)
            panou_rect.center = (latime // 2, inaltime // 2)

            pygame.draw.rect(display_window, (25, 25, 25), panou_rect, border_radius=12)
            pygame.draw.rect(display_window, (0, 255, 0), panou_rect, width=2, border_radius=12)

            if panou_deschis == "reguli":
                titlu = font_titlu_panou.render("Reguli", True, (255, 255, 255))
                display_window.blit(titlu, titlu.get_rect(center=(latime // 2, inaltime // 2 - 110)))

                linii_reguli = [
                    "Ajuta sarpele sa manance cat mai multe mere.",
                    "Cu fiecare mar, sarpele creste. Scopul este sa umpli tabla.",
                    "Marul rosu valoreaza 1 punct.",
                    "Marul albastru valoreaza 2 puncte."
                ]

                y_curent = inaltime // 2 - 45
                for linie in linii_reguli:
                    txt = font_text_panou.render(linie, True, (220, 220, 220))
                    display_window.blit(txt, txt.get_rect(center=(latime // 2, y_curent)))
                    y_curent += 35

            elif panou_deschis == "skins":
                titlu = font_titlu_panou.render("Skins", True, (255, 255, 255))
                display_window.blit(titlu, titlu.get_rect(center=(latime // 2, inaltime // 2 - 90)))

                mesaj = font_text_panou.render(f"Culoarea curenta: {skin_curent}", True, (200, 200, 200))
                display_window.blit(mesaj, mesaj.get_rect(center=(latime // 2, inaltime // 2 - 10)))

            # Butonul Inapoi comun pentru ambele panouri
            display_window.blit(text_inapoi, rect_inapoi)

        pygame.display.update()
        clock.tick(30)