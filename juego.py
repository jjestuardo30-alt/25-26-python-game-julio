import pygame
import sys

pygame.init()
pygame.mixer.init()  # Inicializar sistema de sonido

ANCHO, ALTO = 800, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Mi primer juego")

# Fondo 
FONDO_COLOR = (180, 180, 180)
try:
    fondo_img = pygame.image.load("assets\\imagenes\\Castillo.png")
    fondo_img = pygame.transform.scale(fondo_img, (ANCHO, ALTO))
    USAR_FONDO_IMAGEN = True
except:
    USAR_FONDO_IMAGEN = False  

# Sonidos
pygame.mixer.music.load("assets/sonidos/Fondo.wav")
pygame.mixer.music.set_volume(0.4)
pygame.mixer.music.play(-1)

sonido_pasos = pygame.mixer.Sound("assets/sonidos/footsteps.wav")
sonido_orco = pygame.mixer.Sound("assets/sonidos/orc.wav")
sonido_victoria = pygame.mixer.Sound("assets/sonidos/victory.wav")
sonido_muerte = pygame.mixer.Sound("assets/sonidos/gameover.wav")



# Cargar y escalar imagen
personaje_base = pygame.image.load("assets/imagenes/personaje.png")
print(personaje_base)  # Verifica que se carga
personaje_base = pygame.transform.scale(personaje_base, (80, 80))  # Escalado
personaje_img = personaje_base
personaje_rect = personaje_base.get_rect()
personaje_rect.topleft = (100, 100)
velocidad = 2

#ORCO (idle + walk reales)

frames_orco_idle = []
frames_orco_walk = []

for i in range(7):
    idle = pygame.image.load(f"assets/imagenes/IDLE_00{i}.png")
    idle = pygame.transform.scale(idle, (80, 80))
    frames_orco_idle.append(idle)

    walk = pygame.image.load(f"assets/imagenes/WALK_00{i}.png")
    walk = pygame.transform.scale(walk, (80, 80))
    frames_orco_walk.append(walk)

frame_orco = 0
contador_orco = 0
enemigo_img = frames_orco_idle[0]
enemigo_rect = enemigo_img.get_rect()
enemigo_rect.topleft = (700, 50)

vel_orco = 1.5  # Velocidad constante del orco



#Meta(Bandera)

meta_img_base = pygame.image.load("assets/imagenes/flag animation.png")
meta_img_base = pygame.transform.scale(meta_img_base, (80,80))

meta_img = meta_img_base
meta_rect = meta_img.get_rect()
meta_rect.topleft = (2000, 500)
meta_tick = 0

#PLATAFORMAS / provisionales

plataforma_surface = pygame.Surface((200, 40))
plataforma_surface.fill((100, 100, 100))

plataformas = [
    plataforma_surface.get_rect(topleft =(150, 400)),
    plataforma_surface.get_rect(topleft =(450, 300)),
    plataforma_surface.get_rect(topleft =(250, 200)),

    # Nuevas plataformas a lo largo del nivel
    plataforma_surface.get_rect(topleft=(700, 350)),
    plataforma_surface.get_rect(topleft=(1000, 300)),
    plataforma_surface.get_rect(topleft=(1300, 250)),
    plataforma_surface.get_rect(topleft=(1600, 350)),
    plataforma_surface.get_rect(topleft=(1850, 300)),


]

#TRAMPAS PROVISIONALES

trampa_surface = pygame.Surface((200, 40))
trampa_surface.fill((255, 0, 0))

trampas = [
    trampa_surface.get_rect(topleft =(300, 550)),
    trampa_surface.get_rect(topleft =(50, 350)),

    # Nuevas trampas a lo largo del nivel
    trampa_surface.get_rect(topleft=(800, 550)),
    trampa_surface.get_rect(topleft=(1200, 550)),
    trampa_surface.get_rect(topleft=(1500, 550)),
    trampa_surface.get_rect(topleft=(1750, 550)),

    # Trampas sobre plataformas
    trampa_surface.get_rect(topleft=(750, 310)),   # sobre plataforma x=700
    trampa_surface.get_rect(topleft=(1050, 260)),  # sobre plataforma x=1000


]

estado = "jugando"


cam_x = 0 #Camara horizontal

#Fuente para textos

fuente = pygame.font.SysFont("Arial", 60)

# Botón de reinicio
boton_reinicio = pygame.Rect(ANCHO//2 - 100, ALTO//2 + 20, 200, 50)


while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        # Detectar clic en el botón de reinicio
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if estado in ("victoria", "gameover"):
                if boton_reinicio.collidepoint(evento.pos):
                    # Reiniciar juego
                    personaje_rect.topleft = (100, 100)
                    enemigo_rect.topleft = (700, 50)
                    estado = "jugando"
                    cam_x = 0
    

    if estado == "jugando":
               
        #movimiento del personaje o jugador
        teclas = pygame.key.get_pressed()
        moviendo = False

        if teclas[pygame.K_LEFT]:
            personaje_rect.x -= velocidad
            moviendo = True
        if teclas[pygame.K_RIGHT]:
            personaje_rect.x += velocidad
            moviendo = True
        if teclas[pygame.K_UP] and personaje_rect.top > 0:
            personaje_rect.y -= velocidad
            moviendo = True
        if teclas[pygame.K_DOWN] and personaje_rect.bottom < ALTO:
            personaje_rect.y += velocidad
            moviendo = True

        # Sonido de pasos
        if moviendo:
            if not pygame.mixer.Channel(1).get_busy():
                pygame.mixer.Channel(1).play(sonido_pasos)
    

        #Animacion del personaje   

        if moviendo:
            personaje_img = pygame.transform.rotate(personaje_base, 5)
        else:
            personaje_img = personaje_base        


        # Movimiento del orco con velocidad constante
        dx = personaje_rect.x - enemigo_rect.x
        dy = personaje_rect.y - enemigo_rect.y
        dist = max(1, (dx**2 + dy**2) ** 0.5)

        enemigo_rect.x += int(vel_orco * dx / dist)
        enemigo_rect.y += int(vel_orco * dy / dist)
  

        # Separación suave si colisionan
        if enemigo_rect.colliderect(personaje_rect):
            dx = personaje_rect.centerx - enemigo_rect.centerx
            dy = personaje_rect.centery - enemigo_rect.centery
            enemigo_rect.x -= int(dx * 0.1)
            enemigo_rect.y -= int(dy * 0.1) 

        # Animación del orco
        orco_moviendo = abs(dx) > 1 or abs(dy) > 1

        contador_orco += 1
        if contador_orco >= 8:
            frame_orco = (frame_orco + 1) % 7
            contador_orco = 0

        if orco_moviendo:
            enemigo_img = frames_orco_walk[frame_orco]
            if not pygame.mixer.Channel(2).get_busy():
                pygame.mixer.Channel(2).play(sonido_orco)
        else:
            enemigo_img = frames_orco_idle[frame_orco]


               
        
        #Animacion de la bandera
        meta_tick += 1
        if meta_tick >= 30:
            meta_tick = 0
        meta_img = pygame.transform.rotate(meta_img_base, meta_tick % 5 - 2)

        
        
        #Colision con plataforma

        for plataforma in plataformas:
            if personaje_rect.colliderect(plataforma):
                if personaje_rect.bottom > plataforma.top:
                    personaje_rect.bottom = plataforma.top
            
        
        #Colision con trampas (muerte)

        for trampa in trampas:
            if personaje_rect.colliderect(trampa):
                estado = "gameover"
                sonido_muerte.play()


        #COlision con meta (Victoria)

        if personaje_rect.colliderect(meta_rect):
            estado = "victoria"
            sonido_victoria.play()        

        print("Tamaño personaje:", personaje_img.get_size())
        print("Posición personaje:", personaje_rect.x, personaje_rect.y)       
        
        # Actualizar cámara
        cam_x = max(0, personaje_rect.x - ANCHO // 2)

   
   #DIBUJADO
    
    if USAR_FONDO_IMAGEN:
        pantalla.blit(fondo_img, (0, 0))
    else:
        pantalla.fill(FONDO_COLOR) 

    #Dibujar plataformas con scrolling

    for plataformas_rect in plataformas:
        pantalla.blit(plataforma_surface, (plataformas_rect.x - cam_x, plataformas_rect.y))


    # Dibujar trampas con scrolling
    for trampa_rect in trampas:
        pantalla.blit(trampa_surface, (trampa_rect.x - cam_x, trampa_rect.y))    

    # Dibujar orco y personaje con scrolling
    pantalla.blit(enemigo_img, (enemigo_rect.x - cam_x, enemigo_rect.y))
    pantalla.blit(personaje_img, (personaje_rect.x - cam_x, personaje_rect.y))    

    # Dibujar meta con scrolling
    pantalla.blit(meta_img, (meta_rect.x - cam_x, meta_rect.y))

    
    # Pantalla de victoria
    if estado == "victoria":
        texto = fuente.render("VICTORY!", True, (0, 255, 0))
        pantalla.blit(texto, (ANCHO//2 - 150, ALTO//2 - 50))

    # Pantalla de game over
    if estado == "gameover":
        texto = fuente.render("GAME OVER", True, (255, 0, 0))
        pantalla.blit(texto, (ANCHO//2 - 180, ALTO//2 - 50))
    
    #Dibujar boton de reinicio 
    if estado in ("victoria", "gameover"):
        pygame.draw.rect(pantalla, (50, 50, 50), boton_reinicio)
        texto_btn = pygame.font.SysFont("Arial", 40).render("REINICIAR", True, (255, 255, 255))
        pantalla.blit(texto_btn, (boton_reinicio.x + 20, boton_reinicio.y + 5))




    pygame.display.flip()
