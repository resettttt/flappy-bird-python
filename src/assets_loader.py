import os
import urllib.request
import pygame

ASSETS_URLS = {
    'bird': 'https://raw.githubusercontent.com/samuelcust/flappy-bird-assets/master/sprites/yellowbird-midflap.png',
    'pipe': 'https://raw.githubusercontent.com/samuelcust/flappy-bird-assets/master/sprites/pipe-green.png',
    'background': 'https://raw.githubusercontent.com/samuelcust/flappy-bird-assets/master/sprites/background-day.png',
    'ground': 'https://raw.githubusercontent.com/samuelcust/flappy-bird-assets/master/sprites/base.png'
}

SOUND_URLS = {
    'wing': 'https://raw.githubusercontent.com/samuelcust/flappy-bird-assets/master/audio/wing.ogg',
    'hit': 'https://raw.githubusercontent.com/samuelcust/flappy-bird-assets/master/audio/hit.ogg',
    'die': 'https://raw.githubusercontent.com/samuelcust/flappy-bird-assets/master/audio/die.ogg',
    'point': 'https://raw.githubusercontent.com/samuelcust/flappy-bird-assets/master/audio/point.ogg'
}

def download_assets(assets_dir):
    """Descarga los assets desde GitHub"""
    # Crear directorios si no existen
    os.makedirs(os.path.join(assets_dir, 'images'), exist_ok=True)
    os.makedirs(os.path.join(assets_dir, 'sounds'), exist_ok=True)
    
    # Descargar imágenes
    for name, url in ASSETS_URLS.items():
        try:
            filepath = os.path.join(assets_dir, 'images', f"{name}.png")
            if not os.path.exists(filepath):
                print(f"Descargando {name}...")
                urllib.request.urlretrieve(url, filepath)
        except Exception as e:
            print(f"Error descargando {name}: {e}")
    
    # Descargar sonidos
    for name, url in SOUND_URLS.items():
        try:
            filepath = os.path.join(assets_dir, 'sounds', f"{name}.ogg")
            if not os.path.exists(filepath):
                print(f"Descargando sonido {name}...")
                urllib.request.urlretrieve(url, filepath)
        except Exception as e:
            print(f"Error descargando sonido {name}: {e}")

def load_assets(assets_dir):
    """Carga los assets del juego"""
    # Primero intentar descargar los assets
    download_assets(assets_dir)
    
    sprites = {}
    sounds = {}
    
    # Cargar imágenes
    for name in ASSETS_URLS.keys():
        try:
            filepath = os.path.join(assets_dir, 'images', f"{name}.png")
            sprites[name] = pygame.image.load(filepath).convert_alpha()
        except Exception as e:
            print(f"Error cargando sprite {name}: {e}")
            # Crear sprite de fallback
            surf = pygame.Surface((40, 30), pygame.SRCALPHA)
            pygame.draw.rect(surf, (255, 0, 0), surf.get_rect(), 1)
            sprites[name] = surf
    
    # Cargar sonidos
    for name in SOUND_URLS.keys():
        try:
            filepath = os.path.join(assets_dir, 'sounds', f"{name}.ogg")
            sounds[name] = pygame.mixer.Sound(filepath)
        except Exception as e:
            print(f"Error cargando sonido {name}: {e}")
            class SilentSound:
                def play(self): pass
            sounds[name] = SilentSound()
    
    return sprites, sounds