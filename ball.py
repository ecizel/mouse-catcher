import sys
import time

import pygame

class Ball(pygame.sprite.Sprite):
    def __init__(self, speed):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface([50, 50])
        self.image.fill("#eedd00")
        
        screen = pygame.display.get_surface()
        self.rect = self.image.get_rect()
        self.rect.center = (screen.get_width() / 2, screen.get_height() / 2)
        
        # Guardamos a velocidade (pixels por segundo)
        self.speed = speed
        self.max_speed = 1500
        self.acceleration = 20
        
        # Criamos um vetor para rastrear a posição exata em float (evita erros de arredondamento)
        self.pos = pygame.Vector2(self.rect.center)
        self.time = time.time()

    def update(self, dt):
        self.speed += self.acceleration * dt
        self.speed = min(self.speed, self.max_speed)
        # 1. Pega a posição atual do mouse
        mouse_pos = pygame.mouse.get_pos()
        
        # 2. Cria um vetor que aponta da bola para o mouse
        target = pygame.Vector2(mouse_pos)
        direction = target - self.pos
        
        if self.rect.collidepoint(mouse_pos):
            self.speed = 0
            self.acceleration = 0
            self.time = self.time - time.time()
            score = abs(self.time) * 50
            print("Tempo total: %d" % score)
            sys.exit()
        
        # 3. Calcula a distância até o mouse
        distance = direction.length()

        # Só movemos se a bola não estiver exatamente em cima do mouse
        # (Isso evita que ela fique "tremendo" quando chegar no destino)
        if distance > 2:
            # Normalizar o vetor transforma o tamanho dele em 1, mantendo apenas a DIREÇÃO
            direction = direction.normalize()
            
            # Movimento = Direção * Velocidade * Delta Time
            self.pos += direction * self.speed * dt
            
            # Atualiza o rect com a nova posição arredondada
            self.rect.center = (round(self.pos.x), round(self.pos.y))