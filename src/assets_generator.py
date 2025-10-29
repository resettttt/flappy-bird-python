import pygame

def create_basic_images():
    # Crear sprite sheet básico
    sheet = pygame.Surface((120, 30), pygame.SRCALPHA)
    colors = [(255, 200, 0), (255, 170, 0), (255, 140, 0)]  # Tonos de naranja
    for i in range(3):
        pygame.draw.ellipse(sheet.subsurface((i * 40, 0, 40, 30)), colors[i], (0, 0, 40, 30))
        pygame.draw.circle(sheet.subsurface((i * 40, 0, 40, 30)), (0, 0, 0), (32, 10), 2)
    pygame.image.save(sheet, "assets/images/spritesheet.png")
    
    # Crear fondo básico
    bg = pygame.Surface((400, 600))
    bg.fill((78, 192, 202))  # Azul cielo
    pygame.image.save(bg, "assets/images/background.png")
    
    # Crear tubo básico
    pipe = pygame.Surface((70, 320))
    pipe.fill((34, 177, 76))  # Verde
    pygame.draw.rect(pipe, (25, 160, 60), (0, 0, 70, 20))  # Borde superior
    pygame.image.save(pipe, "assets/images/pipe.png")
    
    # Crear suelo básico
    ground = pygame.Surface((400, 100))
    ground.fill((222, 216, 149))  # Arena
    for i in range(0, 400, 40):
        pygame.draw.line(ground, (200, 190, 120), (i, 0), (i, 100), 2)
    pygame.image.save(ground, "assets/images/ground.png")

def create_basic_sounds():
    # Crear sonidos básicos (beeps de diferentes frecuencias)
    sample_rate = 44100
    duration = 0.1  # segundos
    
    def create_beep(freq):
        buf = numpy.sin(2 * numpy.pi * numpy.arange(sample_rate * duration) * freq / sample_rate)
        return (buf * 32767).astype(numpy.int16)
    
    try:
        import numpy
        from scipy.io import wavfile
        
        # Sonido de aleteo (beep agudo)
        wavfile.write("assets/sounds/flap.wav", sample_rate, create_beep(1000))
        
        # Sonido de golpe (beep grave)
        wavfile.write("assets/sounds/hit.wav", sample_rate, create_beep(200))
        
        # Sonido de muerte (beep medio)
        wavfile.write("assets/sounds/die.wav", sample_rate, create_beep(500))
        
        # Sonido de punto (beep muy agudo)
        wavfile.write("assets/sounds/score.wav", sample_rate, create_beep(2000))
    except ImportError:
        # Si no se pueden crear los sonidos, crear archivos vacíos
        for name in ["flap", "hit", "die", "score"]:
            with open(f"assets/sounds/{name}.wav", "wb") as f:
                f.write(b"RIFF$\x00\x00\x00WAVEfmt \x10\x00\x00\x00\x01\x00\x01\x00D\xac\x00\x00\x88X\x01\x00\x02\x00\x10\x00data\x00\x00\x00\x00")