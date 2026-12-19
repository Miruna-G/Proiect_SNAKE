import pygame
import sys

culori_disponibile = [
    ("Green", (0, 255, 0)),
    ("Purple", (155, 89, 182)),
    ("Orange", (255, 165, 0)),
    ("Cyan", (0, 255, 255)),
    ("Pink", (255, 105, 180)),
    ("Yellow", (255, 255, 0)),
]

def obtine_rgb_culoare(nume_culoare):
    # Caută în listă și returnează RGB-ul pentru numele dat (implicit verde)
    for nume, rgb in culori_disponibile:
        if nume == nume_culoare:
            return rgb
    return (0, 255, 0)

def deseneaza_buton_cu_hover(surface, text, font, culoare_text, centru, mouse_pos, culoare_chenar=(120, 120, 120)):
    # Cream textul normal si pozitia lui
    txt_surf = font.render(text, True, culoare_text)
    rect_normal = txt_surf.get_rect(center=centru)
    # Chenarul e putin mai mare decat textul
    chenar_rect = rect_normal.inflate(36, 16)

    # Verificam daca cursorul este peste buton
    este_hover = chenar_rect.collidepoint(mouse_pos)

    if este_hover:
        # Marim usor chenarul si textul 
        chenar_rect = chenar_rect.inflate(10, 6)
        latime_noua = int(txt_surf.get_width() * 1.1)
        inaltime_noua = int(txt_surf.get_height() * 1.1)
        txt_surf = pygame.transform.smoothscale(txt_surf, (latime_noua, inaltime_noua))
        
        culoare_chenar = tuple(min(255, c + 40) for c in culoare_chenar)

    # Desenam chenarul subtire rotunjit si apoi textul centrat
    pygame.draw.rect(surface, culoare_chenar, chenar_rect, width=2, border_radius=14)
    txt_rect = txt_surf.get_rect(center=chenar_rect.center)
    surface.blit(txt_surf, txt_rect)

    return chenar_rect


def afiseaza_meniu(display_window):
    latime, inaltime = display_window.get_size()
    clock = pygame.time.Clock()

    # Font 1
    font_titlu_mare = pygame.font.Font("BubbleBoomRegular-e96nn.ttf", 55)
    font_titlu_buton = pygame.font.Font("BubbleBoomRegular-e96nn.ttf", 28)
    font_titlu_panou = pygame.font.Font("BubbleBoomRegular-e96nn.ttf", 32)
    font_snake = pygame.font.Font("FloofyBubble-lxJ05.ttf", 80)

    # Font 2
    font_soft = pygame.font.Font("NightBubbleRegular-YqDe4.ttf", 25)
    font_soft_panou = pygame.font.Font("NightBubbleRegular-YqDe4.ttf", 25)
    # Variabila care tine minte daca avem un panou deschis 
    panou_deschis = None
    skin_curent = "Green"

    # Initializam dreptunghiurile butoanelor ca sa existe si inainte de primul cadru desenat
    rect_play = pygame.Rect(0, 0, 0, 0)
    rect_skins = pygame.Rect(0, 0, 0, 0)
    rect_reguli = pygame.Rect(0, 0, 0, 0)
    rect_inapoi = pygame.Rect(0, 0, 0, 0)
    randuri_culori = []

    while True:
        mouse_pos = pygame.mouse.get_pos()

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
                        return skin_curent  # Iese din meniu si porneste jocul
                    elif rect_skins.collidepoint(pozitie_mouse):
                        panou_deschis = "Colors"
                    elif rect_reguli.collidepoint(pozitie_mouse):
                        panou_deschis = "How to play"

                # Daca UN panou este deschis, verificam DOAR butonul back
                else:
                    if rect_inapoi.collidepoint(pozitie_mouse):
                        panou_deschis = None
                    elif panou_deschis == "Colors":
                        for nume, rand_rect in randuri_culori:
                            if rand_rect.collidepoint(pozitie_mouse):
                                skin_curent = nume

        # desenare fundal si meniul principal
        display_window.fill((0, 0, 0))

        titlu_snake = font_snake.render("SNAKE", True, (0, 255, 0))
        display_window.blit(titlu_snake, titlu_snake.get_rect(center=(latime // 2, 80)))

        rect_play = deseneaza_buton_cu_hover(
            display_window, "PLAY", font_titlu_mare, (0, 255, 0),
            (latime // 2, inaltime // 2 - 80), mouse_pos, culoare_chenar=(160, 160, 160)
        )
        rect_skins = deseneaza_buton_cu_hover(
            display_window, "Colors", font_titlu_buton, (255, 255, 255),
            (latime // 2, inaltime // 2 + 45), mouse_pos, culoare_chenar=(120, 120, 120)
        )

        # textul mic de sub "colors"
        text_skin_info = font_soft.render(f"Selected color: {skin_curent}", True, (180, 180, 180))
        display_window.blit(text_skin_info, text_skin_info.get_rect(center=(latime // 2, inaltime // 2 + 90)))

        rect_reguli = deseneaza_buton_cu_hover(
            display_window, "How to play", font_titlu_buton, (255, 255, 255),
            (latime // 2, inaltime // 2 - 10), mouse_pos, culoare_chenar=(90, 90, 90)
        )

        # desenare panou
        if panou_deschis is not None:
            overlay = pygame.Surface((latime, inaltime), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 200))
            display_window.blit(overlay, (0, 0))

            panou_latime = 580
            panou_inaltime = 420
            panou_rect = pygame.Rect(0, 0, panou_latime, panou_inaltime)
            panou_rect.center = (latime // 2, inaltime // 2)

            pygame.draw.rect(display_window, (25, 25, 25), panou_rect, border_radius=12)
            pygame.draw.rect(display_window, (0, 255, 0), panou_rect, width=2, border_radius=12)

            if panou_deschis == "How to play":
                titlu = font_titlu_panou.render("How to play", True, (255, 255, 255))
                display_window.blit(titlu, titlu.get_rect(center=(latime // 2, inaltime // 2 - 115)))

                linii_reguli = [
                    "Help the snake eat as many apples as possible.",
                    "The snake grows with every apple it eats.",
                    "Your goal is to fill the board.",
                    "A red apple is worth 1 point.",
                    "A blue apple is worth 2 points."
                ]

                y_curent = inaltime // 2 - 45
                for linie in linii_reguli:
                    txt = font_soft_panou.render(linie, True, (220, 220, 220))
                    display_window.blit(txt, txt.get_rect(center=(latime // 2, y_curent)))
                    y_curent += 36

            elif panou_deschis == "Colors":
                titlu = font_titlu_panou.render("Colors", True, (255, 255, 255))
                display_window.blit(titlu, titlu.get_rect(center=(latime // 2, panou_rect.top + 40)))

                mesaj = font_soft_panou.render(f"Selected: {skin_curent}", True, obtine_rgb_culoare(skin_curent))
                display_window.blit(mesaj, mesaj.get_rect(center=(panou_rect.left + 165, panou_rect.centery - 15)))

                randuri_culori = []
                bloc_latime = 170
                x_start = panou_rect.right - 30 - bloc_latime
                y_start = panou_rect.top + 78

                for nume, rgb in culori_disponibile:
                    rand_rect = pygame.Rect(x_start, y_start, bloc_latime, 32)
                    randuri_culori.append((nume, rand_rect))

                    if nume == skin_curent:
                        pygame.draw.rect(display_window, (55, 55, 55), rand_rect, border_radius=8)
                        pygame.draw.rect(display_window, rgb, rand_rect, width=1, border_radius=8)
                    elif rand_rect.collidepoint(mouse_pos):
                        pygame.draw.rect(display_window, (40, 40, 40), rand_rect, border_radius=8)

                    patrat_rect = pygame.Rect(rand_rect.left + 5, rand_rect.centery - 11, 22, 22)
                    pygame.draw.rect(display_window, rgb, patrat_rect, border_radius=4)

                    txt_culoare = font_soft_panou.render(nume, True, (240, 240, 240))
                    txt_rect = txt_culoare.get_rect(midleft=(patrat_rect.right + 12, rand_rect.centery))
                    display_window.blit(txt_culoare, txt_rect)

                    y_start += 40
            # Butonul Inapoi desenat PESTE panou, ca sa fie vizibil si sa aiba hover
            rect_inapoi = deseneaza_buton_cu_hover(
                display_window, "Back", font_titlu_buton, (0, 255, 0),
                (latime // 2, inaltime // 2 + 160), mouse_pos, culoare_chenar=(140, 140, 140)
            )

        pygame.display.update()
        clock.tick(30)
