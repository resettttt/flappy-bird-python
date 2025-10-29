import pygame
import math
from .config import *

class Bird(pygame.sprite.Sprite):
    def __init__(self, sprites, sounds):
        super().__init__()
        self.sprites = sprites
        self.sounds = sounds
        self.current_frame = 0
        self.last_update = 0
        self.velocity = 0
        self.angle = 0
        self.alive = True
        self.score = 0
        
        # Cargar el sprite del pájaro y ajustar tamaño
        original = sprites['bird'].convert_alpha()
        self.frames = [pygame.transform.scale(original, (BIRD_WIDTH, BIRD_HEIGHT))]
        
        # Configurar sprite inicial
        self.image = self.frames[0]
        self.rect = self.image.get_rect()
        self.rect.x = BIRD_START_X
        self.rect.y = BIRD_START_Y
        
        # Sonidos
        self.flap_sound = sounds.get('wing')
        self.hit_sound = sounds.get('hit')
        self.die_sound = sounds.get('die')
    
    def flap(self):
        if self.alive:
            self.velocity = JUMP_SPEED
            if self.flap_sound:
                self.flap_sound.play()
    
    def update(self):
        if not self.alive:
            return
            
        # Actualizar velocidad y posición
        self.velocity += GRAVITY
        self.rect.y += self.velocity
        
        # Actualizar ángulo basado en la velocidad
        self.angle = max(min(self.velocity * -2, BIRD_MAX_ANGLE), BIRD_MIN_ANGLE)
        
        # Animación
        now = pygame.time.get_ticks()
        if now - self.last_update > BIRD_FLAP_SPEED:
            self.last_update = now
            self.current_frame = (self.current_frame + 1) % len(self.frames)
            center = self.rect.center
            
            # Rotar imagen
            self.image = pygame.transform.rotate(self.frames[self.current_frame], self.angle)
            self.rect = self.image.get_rect(center=center)
        
        # Colisión con bordes
        if self.rect.bottom > WINDOW_HEIGHT - GROUND_HEIGHT or self.rect.top < 0:
            self.die()
    
    def die(self):
        if self.alive:
            self.alive = False
            if self.hit_sound:
                self.hit_sound.play()
                pygame.time.wait(300)  # Pequeña pausa
            if self.die_sound:
                self.die_sound.play()
                pygame.time.wait(500)  # Pausa para el sonido de muerte
    
    def reset(self):
        self.rect.y = BIRD_START_Y
        self.velocity = 0
        self.angle = 0
        self.alive = True
        self.score = 0
        self.current_frame = 0