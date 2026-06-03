# Example file showing a circle moving on screen
import time

import pygame
from ball import Ball

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0


player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
# ... (resto do seu setup igual)

# Criando o vetor da bola: (ângulo em graus, velocidade em pixels por segundo)
# Exemplo: 45 graus de inclinação, velocidade de 200 pixels/segundo

b = Ball(50)

clock.tick(60) 

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # ... (leitura de teclas do player_pos igual)

    # 2. Passando o dt para a bola atualizar a posição corretamente
    b.update(dt) 

    screen.fill("#0099dd")

    # Desenha o seu círculo verde controlado pelo teclado

    # 3. Desenha a bola amarela na tela!
    # Como ela é um Sprite, desenhamos a 'image' dela na posição do 'rect'
    screen.blit(b.image, b.rect)

    pygame.display.flip()
    dt = clock.tick(60) / 1000.0

pygame.quit()

