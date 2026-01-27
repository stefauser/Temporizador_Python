import time
import pygame
import sys


pygame.init()
pygame.mixer.init()

ANCHO_PANTALLA = 640
ALTO_PANTALLA = 480

NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)

fuente = pygame.font.Font(None, 74)
pantalla = pygame.display.set_mode((ANCHO_PANTALLA, ALTO_PANTALLA))
pygame.display.set_caption("Temporizador de alarma")

def mostrar_tiempo_restante(segundos_restantes):

    pantalla.fill(NEGRO)
    minutos_restantes = int(segundos_restantes // 60)
    segundos_restantes_mod = int(segundos_restantes % 60)
    tiempo_formateado = f"{minutos_restantes:02d}:{segundos_restantes_mod:02d}"
    
    texto = fuente.render(tiempo_formateado, True, BLANCO)
    rect_texto = texto.get_rect(center=(ANCHO_PANTALLA // 2, ALTO_PANTALLA // 2))
    pantalla.blit(texto, rect_texto)
    pygame.display.flip()

def alarma(segundos_totales):
    """
    Inicia un temporizador y reproduce un sonido de alarma al finalizar.
    """
    tiempo_inicial = time.time()
    
    
    run = True
    while run:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                run = False

        tiempo_actual = time.time()
        tiempo_transcurrido = tiempo_actual - tiempo_inicial
        segundos_restantes = segundos_totales - tiempo_transcurrido

        if segundos_restantes > 0:
            mostrar_tiempo_restante(segundos_restantes)
        else:
            mostrar_tiempo_restante(0)
            pygame.mixer.music.load("mamichula.mp3.mp3") 
            pygame.mixer.music.play()
            
        
            sonando = True
            while sonando:
                for evento in pygame.event.get():
                    if evento.type == pygame.QUIT:
                        sonando = False
                
                if not pygame.mixer.music.get_busy():
                    sonando = False
            
            run = False

        pygame.time.delay(100) 

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    try:
        minutos = int(input("Ingrese los minutos: "))
        segundos = int(input("Ingrese los segundos: "))
        segundos_totales = minutos * 60 + segundos
        
     
        mostrar_tiempo_restante(segundos_totales)
        pygame.time.delay(1000)

        alarma(segundos_totales)

    except ValueError:
        print("Entrada no válida. Por favor, ingrese números enteros.")
        pygame.quit()
        sys.exit()
        