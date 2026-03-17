import pygame
import random
from assets import *
from config import *

# Definindo Faca, Frutas e Bomba 

class Sprite(pygame.sprite.Sprite):
    def __init__(self, imagem, velocidade=3, direcao='baixo'):
        super().__init__()
        self.image = imagem 
        self.speed = velocidade  #velocidade que cai
        self.direction = direcao  #direção que cai
        self.rect = self.image.get_rect()
        self._posicao_inicial()


        #inicializando a posição de acordo com a direção
    def _posicao_inicial(self):
        if self.direction == 'baixo':
            self.rect.midtop = (random.randint(30, WIDTH - 30), -50)
        elif self.direction == 'esquerda':
            self.rect.midleft = (-50, random.randint(50, HEIGHT - 50))
        elif self.direction == 'direita':
            self.rect.midright = (WIDTH + 50, random.randint(50, HEIGHT - 50))  

            
    def update(self):
        #velocidades em cada direção
        if self.direction == 'baixo':
            self.rect.y += self.speed
        elif self.direction == 'esquerda':
            self.rect.x += self.speed
        elif self.direction == 'direita':
            self.rect.x -= self.speed


class Fruta(Sprite):
    def __init__(self, imagem_fruta, tipo='normal', velocidade=3, direcao='baixo'):
        super().__init__(imagem_fruta, velocidade, direcao)
        self.tipo = tipo
        self.cortada = False  #verifica se foi cortada ou não

class Bomba(Sprite):
    def __init__(self, assets, velocidade=3, direcao='baixo'):
        super().__init__(assets["bomba"], velocidade, direcao)
    


class Particula(pygame.sprite.Sprite):
    def __init__(self, x, y, cor):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((4, 4)) #tamanho da partícula
        self.image.fill(cor) #cor da partícula
        self.rect = self.image.get_rect(center=(x, y))
        self.speed_x = random.randint(-5, 5)  #velocidade horizontal aleatória
        self.speed_y = random.randint(-5, -1)  #velocidade vertical aleatória (só para cima)
        self.life = 20  #quanto tempo ela dura

    def update(self):
        #atualiza a posição da partícula
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        self.life -= 1
        if self.life <= 0:
            self.kill()  #quando acabar a vida, a partícula é removida
