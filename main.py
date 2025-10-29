import pygame
import os
import pygame
from src.game import FlappyBird
from src.assets_loader import load_assets

if __name__ == "__main__":
    # Inicializar pygame
    pygame.init()
    pygame.mixer.init()
    
    # Crear una ventana temporal para cargar imágenes
    pygame.display.set_mode((1, 1), pygame.NOFRAME)
    
    # Cargar assets
    assets_dir = os.path.join(os.path.dirname(__file__), 'assets')
    sprites, sounds = load_assets(assets_dir)
    
    # Cerrar la ventana temporal
    pygame.display.quit()
    
    # Iniciar el juego
    game = FlappyBird(sprites, sounds)
    game.run()