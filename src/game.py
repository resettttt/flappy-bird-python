import pygame
import sys
import json
import os
from .config import *
from .bird import Bird
from .pipes import PipeManager

class FlappyBird:
    def __init__(self, sprites, sounds):
        pygame.init()
        pygame.mixer.init()
        
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        
        # Guardar assets
        self.sprites = sprites
        self.sounds = sounds
        
        # Preparar imágenes
        self.background = pygame.transform.scale(sprites['background'].convert(), (WINDOW_WIDTH, WINDOW_HEIGHT))
        self.ground = pygame.transform.scale(sprites['ground'].convert_alpha(), (WINDOW_WIDTH, GROUND_HEIGHT))
        self.ground_scroll = 0
        
        # Fuentes
        font_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'assets', 'fonts', 'PressStart2P.ttf')
        self.font = pygame.font.Font(font_path, 16)
        self.big_font = pygame.font.Font(font_path, 32)
        
        # Componentes del juego
        self.bird = Bird(sprites, sounds)
        self.pipe_manager = PipeManager(sprites, sounds)
        
        # Estado del juego
        self.state = GameState.MENU
        self.high_score = self.load_high_score()
    
    def load_high_score(self):
        try:
            with open('high_score.json', 'r') as f:
                return json.load(f)['high_score']
        except:
            return 0
    
    def save_high_score(self):
        with open('high_score.json', 'w') as f:
            json.dump({'high_score': self.high_score}, f)
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if self.state == GameState.MENU:
                        self.state = GameState.PLAYING
                    elif self.state == GameState.PLAYING:
                        self.bird.flap()
                    elif self.state == GameState.GAME_OVER:
                        self.reset_game()
        return True
    
    def update(self):
        if self.state == GameState.PLAYING:
            self.bird.update()
            self.pipe_manager.update(self.bird)
            
            # Actualizar scroll del suelo
            self.ground_scroll -= PIPE_SPEED
            if abs(self.ground_scroll) > 35:
                self.ground_scroll = 0
            
            # Verificar game over
            if not self.bird.alive:
                self.state = GameState.GAME_OVER
                if self.bird.score > self.high_score:
                    self.high_score = self.bird.score
                    self.save_high_score()
    
    def draw_text(self, text, font, color, x, y, centered=True):
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect()
        if centered:
            text_rect.centerx = x
            text_rect.centery = y
        else:
            text_rect.x = x
            text_rect.y = y
        self.screen.blit(text_surface, text_rect)
    
    def draw(self):
        # Dibujar fondo
        self.screen.blit(self.background, (0, 0))
        
        # Dibujar tubos
        self.pipe_manager.pipes.draw(self.screen)
        
        # Dibujar suelo con scroll
        self.screen.blit(self.ground, (self.ground_scroll, WINDOW_HEIGHT - GROUND_HEIGHT))
        self.screen.blit(self.ground, (self.ground_scroll + WINDOW_WIDTH, WINDOW_HEIGHT - GROUND_HEIGHT))
        
        # Dibujar pájaro
        self.screen.blit(self.bird.image, self.bird.rect)
        
        # Dibujar interfaz según el estado
        if self.state == GameState.MENU:
            self.draw_text("FLAPPY BIRD", self.big_font, WHITE, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 3)
            self.draw_text("Presiona ESPACIO para comenzar", self.font, WHITE, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)
            self.draw_text(f"High Score: {self.high_score}", self.font, WHITE, WINDOW_WIDTH // 2, WINDOW_HEIGHT * 2 // 3)
        
        elif self.state == GameState.PLAYING:
            self.draw_text(f"Score: {int(self.bird.score)}", self.font, WHITE, 10, 10, False)
        
        elif self.state == GameState.GAME_OVER:
            self.draw_text("¡GAME OVER!", self.big_font, WHITE, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 3)
            self.draw_text(f"Score: {int(self.bird.score)}", self.font, WHITE, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)
            self.draw_text(f"High Score: {self.high_score}", self.font, WHITE, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 40)
            self.draw_text("Presiona ESPACIO para reiniciar", self.font, WHITE, WINDOW_WIDTH // 2, WINDOW_HEIGHT * 2 // 3)
        
        pygame.display.flip()
    
    def reset_game(self):
        self.bird.reset()
        self.pipe_manager.reset()
        self.state = GameState.PLAYING
    
    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()