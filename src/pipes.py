import pygame
import random
from .config import *

class Pipe(pygame.sprite.Sprite):
    def __init__(self, x, sprite, inverted=False):
        super().__init__()
        
        # Usar el sprite del tubo
        self.image = sprite.copy()
        if inverted:
            self.image = pygame.transform.flip(self.image, False, True)
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        
        if inverted:
            self.rect.bottom = random.randint(100, WINDOW_HEIGHT - PIPE_GAP - 100)
        else:
            self.rect.top = self.rect.bottom + PIPE_GAP
        
        self.passed = False
    
    def update(self):
        self.rect.x -= PIPE_SPEED
        if self.rect.right < 0:
            self.kill()

class PipeManager:
    def __init__(self, sprites, sounds):
        self.pipes = pygame.sprite.Group()
        self.last_spawn = 0
        pipe_sprite = sprites['pipe'].convert_alpha()
        self.sprite = pygame.transform.scale(pipe_sprite, (70, 400))  # Altura ajustada para mejor jugabilidad
        self.score_sound = sounds.get('point')
    
    def spawn_pipes(self):
        now = pygame.time.get_ticks()
        if now - self.last_spawn > PIPE_SPAWN_TIME:
            x = WINDOW_WIDTH + 100
            top_pipe = Pipe(x, self.sprite, True)
            bottom_pipe = Pipe(x, self.sprite, False)
            bottom_pipe.rect.top = top_pipe.rect.bottom + PIPE_GAP
            
            self.pipes.add(top_pipe)
            self.pipes.add(bottom_pipe)
            self.last_spawn = now
    
    def update(self, bird):
        self.spawn_pipes()
        self.pipes.update()
        
        # Verificar colisiones
        if pygame.sprite.spritecollide(bird, self.pipes, False):
            bird.die()
        
        # Actualizar puntuación
        for pipe in self.pipes:
            if pipe.rect.right < bird.rect.left and not pipe.passed:
                pipe.passed = True
                bird.score += 0.5  # Sumar 0.5 por cada tubo (son pares)
                if bird.score.is_integer() and self.score_sound:  # Reproducir sonido solo cuando pasa ambos tubos
                    self.score_sound.play()
    
    def reset(self):
        self.pipes.empty()
        self.last_spawn = 0