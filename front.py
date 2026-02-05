import random
import math
import pygame
pygame.init()
# pantalla = establecer modo (alto y ancho)
screen = pygame.display.set_mode((800, 600))
# titulo e icono
pygame.display.set_caption("Invasion Negrinigena")
icono = pygame.image.load("perro (1).png")
pygame.display.set_icon(icono)
fondo = pygame.image.load('v1015-104a.jpg')
fondo2 = pygame.transform.scale(fondo,(800,600))


# variable jugador
img_jugador = pygame.image.load("cara-de-perro (1).png")
jugador_x = 368
jugador_y = 500
jugador_x_cambio = 0
# enemigo
img_daisy = []
daisy_x = []
daisy_y = []
daisy_x_cambio = []
daisy_y_cambio = []
cantidad_enemigos = 8
for e in range(cantidad_enemigos):
    img_daisy.append(pygame.image.load("perro-perdiguero-de-oro.png"))
    daisy_x.append(random.randint(0, 736))
    daisy_y.append(random.randint(50, 200))
    daisy_x_cambio.append(0.28)
    daisy_y_cambio.append(50)


# bala
img_bala = pygame.image.load("jamon.png")
bala_x = 0
bala_y = 500
bala_x_cambio = 0
bala_y_cambio = 1.5
bala_visible = False
# puntaje
puntaje = 0
fuente = pygame.font.Font('freesansbold.ttf',32)
texto_x = 10
texto_y = 10
# texto final
fuentefinal = pygame.font.Font('freesansbold.ttf', 40)

def texto_final():
    mifuentefinal = fuentefinal.render("GAME OVER", True, (0,0,0))
    screen.blit(mifuentefinal, (60,200))
# funcion mostrar puntaje
def mostrarpuntaje(x,y):
    texto = fuente.render(f"Puntaje: {puntaje}", True, (0,0,0))
    screen.blit(texto,(x,y))

ejecutar = True

# funcion jugador
def jugador(x, y):
    screen.blit(img_jugador, (x,y))
# funcion enemigo
def daisy(x, y,ene):
    screen.blit(img_daisy[ene], (x,y))
# funcion disparar bala
def disparar_bala(x,y):
    global bala_visible
    bala_visible = True
    screen.blit(img_bala,(x + 16, y + 10))
# funcion detectar colision
def colision(x_1, y_1, x_2, y_2):
    distancia = math.sqrt(math.pow(x_1 - x_2, 2) + math.pow(y_2 - y_1, 2))
    if distancia < 27:
        return True
    else:
        return False

#loop
while ejecutar:
    # imagen fondo
    screen.blit(fondo2, (0, 0))
    # modificar ubicacion
    # +,- en base eje x izq derecha
    # jugador_x += 0.1
# cerrar
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutar = False
            #presionar flecha
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_LEFT:
                jugador_x_cambio = -0.3
            if evento.key == pygame.K_RIGHT:
                jugador_x_cambio = 0.3
            if evento.key == pygame.K_SPACE:
                if not bala_visible:
                  bala_x = jugador_x
                  disparar_bala(bala_x, bala_y)

# soltar flecha
        if evento.type == pygame.KEYUP:
            if evento.key == pygame.K_LEFT or evento.key == pygame.K_RIGHT:
                jugador_x_cambio = 0
# ubicacion jugador
    jugador_x += jugador_x_cambio
# mantener en cuadro jugador
    if jugador_x <= 0:
        jugador_x = 0
    elif jugador_x >= 736:
        jugador_x = 736

    # ubicacion enemigo
    for e in range(cantidad_enemigos):
        #fin del juego
        if daisy_y[e] > 500:
            for k in range(cantidad_enemigos):
                daisy_y[k] = 1000
            texto_final()
            break

        daisy_x[e] += daisy_x_cambio[e]
    # mantener en cuadro enemigo
        if daisy_x[e] <= 0:
            daisy_x_cambio[e] = 0.3
            daisy_y[e] += daisy_y_cambio[e]
        elif daisy_x[e] >= 736:
            daisy_x_cambio[e] = -0.3
            daisy_y[e] += daisy_y_cambio[e]
        #colision
        choque = colision(daisy_x[e], daisy_y[e], bala_x, bala_y)
        if choque:
           bala_y = 500
           bala_visible = False
           puntaje += 1
           daisy_x[e] = random.randint(0, 736)
           daisy_y[e] = random.randint(50, 200)
        daisy(daisy_x[e], daisy_y[e], e)
    #movimiento bala
    if bala_y <= -64:
        bala_y = 500
        bala_visible = False


    if bala_visible:
        disparar_bala(bala_x, bala_y)
        bala_y -= bala_y_cambio



    jugador(jugador_x, jugador_y)
    mostrarpuntaje(texto_x,texto_y)




# actualizar
    pygame.display.update()

