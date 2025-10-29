import os
import pygame

# Rutas
BASE_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_PATH = os.path.join(BASE_PATH, 'assets')
IMAGES_PATH = os.path.join(ASSETS_PATH, 'images')
SOUNDS_PATH = os.path.join(ASSETS_PATH, 'sounds')

# Configuración de la ventana
WINDOW_WIDTH = 400
WINDOW_HEIGHT = 600
FPS = 60
TITLE = "Flappy Bird"

# Colores
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
SKY_BLUE = (78, 192, 202)
GREEN = (34, 177, 76)
ORANGE = (255, 127, 39)

# Configuración del juego
GRAVITY = 0.5
JUMP_SPEED = -8
PIPE_SPEED = 3
PIPE_SPAWN_TIME = 1500  # milisegundos
PIPE_GAP = 150
GROUND_HEIGHT = 100

# Bird settings
BIRD_START_X = 80
BIRD_START_Y = WINDOW_HEIGHT // 2
BIRD_WIDTH = 40
BIRD_HEIGHT = 30
BIRD_FLAP_SPEED = 100  # milisegundos por frame
BIRD_MAX_ANGLE = 25
BIRD_MIN_ANGLE = -90

# Nombres de archivos
SPRITE_SHEET = 'spritesheet.png'
BACKGROUND_IMG = 'background.png'
GROUND_IMG = 'ground.png'

# Sonidos
FLAP_SOUND = 'flap.wav'
SCORE_SOUND = 'score.wav'
HIT_SOUND = 'hit.wav'
DIE_SOUND = 'die.wav'

# Estados del juego
class GameState:
    MENU = "menu"
    PLAYING = "playing"
    GAME_OVER = "game_over"