import pygame
import random
import os
import json

# Inicializar Pygame y mixer para los sonidos
pygame.init()
pygame.mixer.init()

# Dimensiones de la ventana
WIDTH, HEIGHT = 400, 600
ventana = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

# Cargar o crear archivo de mejor puntuación
def cargar_mejor_puntuacion():
    try:
        with open('mejor_puntuacion.json', 'r') as f:
            return json.load(f)['mejor_puntuacion']
    except:
        return 0

def guardar_mejor_puntuacion(puntuacion):
    with open('mejor_puntuacion.json', 'w') as f:
        json.dump({'mejor_puntuacion': puntuacion}, f)

# Colores
BLANCO = (255, 255, 255)
AZUL = (0, 150, 255)
VERDE = (0, 200, 0)
ROJO = (255, 0, 0)
NEGRO = (0, 0, 0)

class Pajaro:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.velocidad = 0
        self.radio = 20
        self.gravedad = 0.5
        self.fuerza_salto = -8
        self.vivo = True
        self.animacion_contador = 0
        
    def saltar(self):
        self.velocidad = self.fuerza_salto
        
    def actualizar(self):
        self.velocidad += self.gravedad
        self.y += self.velocidad
        self.animacion_contador = (self.animacion_contador + 1) % 30
        
    def dibujar(self, superficie):
        color = ROJO if self.animacion_contador < 15 else (200, 0, 0)
        pygame.draw.circle(superficie, color, (self.x, int(self.y)), self.radio)

class Tubo:
    def __init__(self, x, altura_hueco):
        self.x = x
        self.altura_hueco = altura_hueco
        self.ancho = 70
        self.espacio = 150
        self.velocidad = 3
        self.color = VERDE
        self.pasado = False
        
    def actualizar(self):
        self.x -= self.velocidad
        
    def dibujar(self, superficie):
        pygame.draw.rect(superficie, self.color, (self.x, 0, self.ancho, self.altura_hueco))
        pygame.draw.rect(superficie, self.color, 
                        (self.x, self.altura_hueco + self.espacio, 
                         self.ancho, HEIGHT - self.altura_hueco - self.espacio))

class Juego:
    def __init__(self):
        self.pajaro = Pajaro(60, HEIGHT // 2)
        self.tubos = []
        self.puntuacion = 0
        self.mejor_puntuacion = cargar_mejor_puntuacion()
        self.estado = "INICIO"  # INICIO, JUGANDO, GAMEOVER
        self.font = pygame.font.SysFont(None, 36)
        self.font_grande = pygame.font.SysFont(None, 72)
        self.crear_tubo()
        
    def crear_tubo(self):
        altura = random.randint(80, HEIGHT - 230)
        self.tubos.append(Tubo(WIDTH, altura))

    def actualizar(self):
        if self.estado == "JUGANDO":
            self.pajaro.actualizar()
            
            # Actualizar tubos
            for tubo in self.tubos:
                tubo.actualizar()
                
                # Verificar colisiones
                if (self.pajaro.x + self.pajaro.radio > tubo.x and 
                    self.pajaro.x - self.pajaro.radio < tubo.x + tubo.ancho):
                    if (self.pajaro.y - self.pajaro.radio < tubo.altura_hueco or 
                        self.pajaro.y + self.pajaro.radio > tubo.altura_hueco + tubo.espacio):
                        self.game_over()
                        
                # Aumentar puntuación
                if not tubo.pasado and tubo.x + tubo.ancho < self.pajaro.x:
                    self.puntuacion += 1
                    if self.puntuacion > self.mejor_puntuacion:
                        self.mejor_puntuacion = self.puntuacion
                        guardar_mejor_puntuacion(self.mejor_puntuacion)
                    tubo.pasado = True
            
            # Eliminar tubos fuera de pantalla
            self.tubos = [t for t in self.tubos if t.x + t.ancho > 0]
            
            # Crear nuevos tubos
            if len(self.tubos) == 0 or self.tubos[-1].x < WIDTH - 200:
                self.crear_tubo()
            
            # Verificar colisión con bordes
            if self.pajaro.y + self.pajaro.radio > HEIGHT or self.pajaro.y - self.pajaro.radio < 0:
                self.game_over()
                
    def game_over(self):
        self.estado = "GAMEOVER"
        
    def reiniciar(self):
        self.pajaro = Pajaro(60, HEIGHT // 2)
        self.tubos = []
        self.puntuacion = 0
        self.crear_tubo()
        self.estado = "JUGANDO"
        
    def dibujar(self):
        ventana.fill(AZUL)
        
        # Dibujar tubos
        for tubo in self.tubos:
            tubo.dibujar(ventana)
            
        # Dibujar pájaro
        self.pajaro.dibujar(ventana)
        
        # Dibujar puntuación
        puntuacion_texto = self.font.render(f"Puntuación: {self.puntuacion}", True, BLANCO)
        mejor_texto = self.font.render(f"Mejor: {self.mejor_puntuacion}", True, BLANCO)
        ventana.blit(puntuacion_texto, (10, 10))
        ventana.blit(mejor_texto, (10, 50))
        
        if self.estado == "INICIO":
            titulo = self.font_grande.render("FLAPPY BIRD", True, BLANCO)
            instrucciones = self.font.render("Presiona ESPACIO para comenzar", True, BLANCO)
            ventana.blit(titulo, (WIDTH//2 - titulo.get_width()//2, HEIGHT//3))
            ventana.blit(instrucciones, (WIDTH//2 - instrucciones.get_width()//2, HEIGHT//2))
        elif self.estado == "GAMEOVER":
            game_over = self.font_grande.render("¡GAME OVER!", True, BLANCO)
            reiniciar = self.font.render("Presiona R para reiniciar", True, BLANCO)
            ventana.blit(game_over, (WIDTH//2 - game_over.get_width()//2, HEIGHT//3))
            ventana.blit(reiniciar, (WIDTH//2 - reiniciar.get_width()//2, HEIGHT//2))

# Iniciar el juego
juego = Juego()
reloj = pygame.time.Clock()
ejecutando = True

while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                if juego.estado == "INICIO":
                    juego.estado = "JUGANDO"
                elif juego.estado == "JUGANDO":
                    juego.pajaro.saltar()
            if evento.key == pygame.K_r and juego.estado == "GAMEOVER":
                juego.reiniciar()
    
    juego.actualizar()
    juego.dibujar()
    pygame.display.update()
    reloj.tick(60)

pygame.quit()