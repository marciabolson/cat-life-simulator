import pygame
from src.cenario import desenhar_cenario
from src.gato import Gato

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

# Características dos gatos
# Gato(nome, cor RGB, posição X, posição Y, tamanho)
#
# RGB: (vermelho, verde, azul) - valores de 0 a 255
# X: esquerda (-) e direita (+)
# Y: cima (-) e baixo (+)
# Tamanho: fator de escala (1.0 = normal, 0.5 = metade do tamanho, 2.0 = dobro do tamanho)

amarillo = Gato("Amarillo", (217, 155, 88), 130, 560, 1.3)
fafnir = Gato("Fafnir", (50, 45, 46), 310, 560, 1.3)
mist = Gato("Mist", (19, 22, 18), 500, 560, 1.1)
fenrir = Gato("Fenrir", (235, 230, 220), 680, 560, 1.3)
onix = Gato("Ônix", (45, 45, 45), 850, 560, 1.5)

# Lista de gatos
gatos = [amarillo, fafnir, mist, fenrir, onix]

# Mantém o jogo aberto
executando = True

while executando:

    # Verifica os eventos do usuário
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False

    # Preenche o fundo da janela
    desenhar_cenario(tela)

    # Desenhar todos os gatos
    for gato in gatos:
        gato.desenhar(tela)

    # Atualiza a tela
    pygame.display.flip()

    # Limita o jogo a 60 FPS
    relogio.tick(60)

# Encerra o jogo
pygame.quit()