import pygame


class Gato:

    def __init__(self, nome, cor, x, y, tamanho=1.0):
        self.nome = nome
        self.cor = cor
        self.x = x
        self.y = y
        self.tamanho = tamanho


    def desenhar(self, tela_original):

        tela = pygame.Surface((120, 120), pygame.SRCALPHA)

        x = 50
        y = 60

        # Cores especiais do Fenrir
        preto = (45, 45, 45)
        marrom = (150, 108, 73)
        branco = (235, 230, 220)        

        # Rabo - fazer antes para ficar atrás do corpo
        # Rabo
        if self.nome == "Fenrir":
            cor_rabo = preto
        else:
            cor_rabo = self.cor

        pygame.draw.line(
            tela, cor_rabo,
            (x + 20, y + 20),
            (x + 45, y - 5), 10
        )

        pygame.draw.circle(
            tela, cor_rabo,
            (x + 45, y - 5), 5
        )        

        # Corpo do gato
        pygame.draw.ellipse(
            tela, self.cor,
            (x - 25, y, 50, 45)
        )

        # Cabeça do gato
        pygame.draw.circle(
            tela, self.cor,
            (x, y - 10), 30
        )

        # Pelagem do rosto do Fenrir
        if self.nome == "Fenrir":

            # Lado esquerdo preto
            pygame.draw.circle(
                tela, preto,
                (x, y - 10), 30,
                draw_top_left=True,
                draw_bottom_left=True
            )

            # Lado direito marrom
            pygame.draw.circle(
                tela, marrom,
                (x, y - 10), 30,
                draw_top_right=True,
                draw_bottom_right=True
            )

            # Faixa branca central
            pygame.draw.polygon(
                tela, branco,
                [(x, y - 40),
                 (x - 3, y - 25),
                 (x - 8, y - 13),
                 (x - 17, y - 3),
                 (x - 28, y),
                 (x - 22, y + 10),
                 (x - 12, y + 17),
                 (x, y + 20),
                 (x + 12, y + 17),
                 (x + 22, y + 10),
                 (x + 28, y),
                 (x + 17, y - 3),
                 (x + 8, y - 13),
                 (x + 3, y - 25)]
            )

        # Cores das orelhas
        if self.nome == "Fenrir":
            cor_orelha_esquerda = preto
            cor_orelha_direita = marrom
        else:
            cor_orelha_esquerda = self.cor
            cor_orelha_direita = self.cor

        # Orelha esquerda
        pygame.draw.polygon(
            tela, cor_orelha_esquerda,
            [(x - 25, y - 10),
             (x - 25, y - 45),
             (x - 5, y - 25)]
        )

        # Orelha direita
        pygame.draw.polygon(
            tela, cor_orelha_direita,
            [(x + 25, y - 10),
             (x + 25, y - 45),
             (x + 5, y - 25)]
        )


        # Olho esquerdo
        pygame.draw.circle(
            tela, (180, 220, 120),
            (x - 12, y - 15), 6
        )

        # Olho direito
        pygame.draw.circle(
            tela, (180, 220, 120),
            (x + 12, y - 15), 6
        )

        # Pupila esquerda
        pygame.draw.circle(
            tela, (20, 20, 20),
            (x - 12, y - 15), 3
        )

        # Pupila direita
        pygame.draw.circle(
            tela, (20, 20, 20),
            (x + 12, y - 15), 3
        )        

        # Nariz
        pygame.draw.polygon(
            tela, (240, 150, 170),
            [(x - 4, y - 5),
             (x + 4, y - 5),
             (x, y)]
        )

        # Interior da orelha esquerda
        pygame.draw.polygon(
            tela, (210, 140, 160),
            [(x - 22, y - 25),
             (x - 22, y - 39),
             (x - 12, y - 28)]
        )

        # Interior da orelha direita
        pygame.draw.polygon(
            tela, (210, 140, 160),
            [(x + 22, y - 25),
             (x + 22, y - 39),
             (x + 12, y - 28)]
        )

        # Bigodes
        for lado in [-1, 1]:

            for altura in [-5, 0, 5]:

                pygame.draw.line(
                    tela, (160, 160, 160),
                    (x + lado * 8, y + altura),
                    (x + lado * 35, y + altura - 3),
                    1
                )   
        # Boca
        pygame.draw.lines(
            tela, (160, 160, 160), False,
            [(x - 6, y + 3),
             (x - 3, y + 6),
             (x, y + 2),
             (x + 3, y + 6),
             (x + 6, y + 3)],
            2
        ) 
        
        # Redimensionar o gato
        largura = int(120 * self.tamanho)
        altura = int(120 * self.tamanho)

        gato_redimensionado = pygame.transform.smoothscale(
            tela, (largura, altura)
        )

        # Exibir na janela principal
        tela_original.blit(
            gato_redimensionado,
            (int(self.x - 50 * self.tamanho),
             int(self.y - 60 * self.tamanho))
        )                       

