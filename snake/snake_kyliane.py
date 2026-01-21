import pygame, sys, random

pygame.init()

size = largeur, hauteur = 800, 600
noir = 0, 0, 0
couleur_carre = (0, 0, 255)
position_carre_x, position_carre_y = (hauteur - 15) // 2, (hauteur - 15) // 2
dx, dy = 2, 0
couleur_pomme = (255, 0, 0)
clock = pygame.time.Clock()
ecran = pygame.display.set_mode(size)
pygame.display.set_caption('Jeu snake Kyliane')
position = True
taille_carre = 15  
taille_pomme = 15
serpent = [(position_carre_x, position_carre_y)]

def nouvelle_position_pomme():
    return random.randint(1, largeur - taille_pomme), random.randint(1, hauteur - taille_pomme)

position_pomme_x, position_pomme_y = nouvelle_position_pomme()

while True:
    ecran.fill(noir)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

    pygame.draw.rect(ecran, couleur_carre, (position_carre_x, position_carre_y, taille_carre, taille_carre))
    
    position_carre_x += dx
    position_carre_y += dy
    
    serpent.insert(0,(position_carre_x, position_carre_y))
    
    
    if (position_carre_x < 0 or position_carre_x + taille_carre > largeur or 
        position_carre_y < 0 or position_carre_y + taille_carre > hauteur):
        sys.exit()
    
    
    if position_carre_x <= position_pomme_x + taille_pomme and position_carre_x + taille_carre >= position_pomme_x and \
            position_carre_y <= position_pomme_y + taille_pomme and position_carre_y + taille_carre >= position_pomme_y:
        position_pomme_x, position_pomme_y = nouvelle_position_pomme()
        serpent.append(serpent[-1])
        
    else:
        serpent.pop()

    
    for segment in serpent:
        pygame.draw.rect(ecran, couleur_carre, (segment[0], segment[1], taille_carre, taille_carre))

    pygame.draw.rect(ecran, couleur_pomme, (position_pomme_x, position_pomme_y, taille_pomme, taille_pomme))
    
    touches = pygame.key.get_pressed()
    if touches[pygame.K_LEFT]:
        if dx != 2:
            dx = -2
            dy = 0
    if touches[pygame.K_RIGHT]:
        if dx != -2:
            dx = 2
            dy = 0
    if touches[pygame.K_UP]:
        if dy != 2:
            dx = 0
            dy = -2
    if touches[pygame.K_DOWN]:
        if dy != -2:
            dx = 0
            dy = 2

    position_carre_x = max(0, min(largeur - taille_carre, position_carre_x))
    position_carre_y = max(0, min(hauteur - taille_carre, position_carre_y))

    clock.tick(60)
    pygame.display.update()
    