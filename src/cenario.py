import pygame


def desenhar_cenario(tela):

    # Parede
    tela.fill((245, 225, 220))

    # Piso de madeira
    pygame.draw.rect(
        tela, (190, 150, 115),
        (0, 350, 1000, 300)
    )

    # Divisões das tábuas do piso
    for y in range(350, 650, 40):
        pygame.draw.line(
            tela, (165, 125, 95),
            (0, y), (1000, y), 2
        )

    # Rodapé
    pygame.draw.rect(
        tela, (255, 245, 235),
        (0, 335, 1000, 15)
    )

    # Moldura da janela
    pygame.draw.rect(
        tela, (255, 250, 240),
        (380, 50, 240, 190),
        border_radius=8
    )

    # Céu
    pygame.draw.rect(
        tela, (170, 215, 240),
        (395, 65, 210, 160)
    )

    # Divisórias da janela
    pygame.draw.line(
        tela, (255, 250, 240),
        (500, 65), (500, 225), 8
    )

    pygame.draw.line(
        tela, (255, 250, 240),
        (395, 145), (605, 145), 8
    )

    # Tapete
    pygame.draw.ellipse(
        tela, (220, 175, 190),
        (300, 430, 400, 150)
    )

    # Encosto do sofá
    pygame.draw.rect(
        tela, (185, 145, 165),
        (70, 230, 260, 110),
        border_radius=20
    )

    # Assento do sofá
    pygame.draw.rect(
        tela, (210, 170, 185),
        (70, 310, 260, 65),
        border_radius=15
    )

    # Caminhas dos quatro gatos
    for x in range(60, 960, 180):

        pygame.draw.ellipse(
            tela, (165, 120, 100),
            (x, 570, 150, 65)
        )

        pygame.draw.ellipse(
            tela, (245, 205, 180),
            (x + 12, 578, 126, 45)
        )