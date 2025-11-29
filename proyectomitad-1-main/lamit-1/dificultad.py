import pygame
from constantes import *
from funciones import *

pygame.init()

boton_facil = crear_elemento_juego("texturas/marco/comun.jpg", 150, 125, 90, 10)
boton_normal = crear_elemento_juego("texturas/marco/comun.jpg", 150, 125, 250, 10)
boton_dificil = crear_elemento_juego("texturas/marco/comun.jpg", 150, 125, 410, 10)

boton_volver = crear_elemento_juego("texturas/iconos/volver.png", 55, 40, 10, 10)

fondo_dificultad = pygame.transform.scale(pygame.image.load("texturas/fondo/cambiar_dif.jpg"), PANTALLA)
lista_botones_dificultad = crear_lista_botones("texturas/textura_respuesta.jpg", 150, 125, 3)
lista_texto_dificultad = ["FACIL", "NORMAL", "DIFICIL"]

def mostrar_dificultad(pantalla: pygame.Surface, cola_eventos) -> str:
    ventana = "dificultad"
    for evento in cola_eventos:
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            for i in range(len(lista_botones_dificultad)):
                if lista_botones_dificultad[i]["rectangulo"].collidepoint(evento.pos):
                    SONIDO_CLICK.play()
                    return lista_texto_dificultad[i].lower()
    pantalla.blit(fondo_dificultad, (0, 0))
    for i in range(len(lista_botones_dificultad)):
        mostrar_texto(
            lista_botones_dificultad[i]["superficie"],
            lista_texto_dificultad[i],
            (90, 10),
            FUENTE_ARIAL_30_NEGRITA,
            COLOR_BLANCO
        )
        pantalla.blit(lista_botones_dificultad[i]["superficie"], lista_botones_dificultad[i]["rectangulo"])
    return ventana