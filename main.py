import pygame
from src.cenario import desenhar_cenario

# Inicializa o Pygame
pygame.init()

# Define as dimensões da janela
LARGURA = 1000
ALTURA = 650

# Cria a janela do jogo
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Cat Life Simulator")

# Define a cor de fundo
COR_FUNDO = (245, 230, 220)

# Controla a velocidade do jogo
relogio = pygame.time.Clock()

# Mantém o jogo aberto
executando = True

while executando:

    # Verifica os eventos do usuário
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False

    # Preenche o fundo da janela
    desenhar_cenario(tela)

    # Atualiza a tela
    pygame.display.flip()

    # Limita o jogo a 60 FPS
    relogio.tick(60)

# Encerra o jogo
pygame.quit()