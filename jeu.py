import math
import pygame

# Dimensions de la fenêtre
LARGEUR = 360
HAUTEUR = 600

# Paramètres modifiables
VITESSE_VAISSEAU = 3  # pixels par image


class Vaisseau:
    """
        Vaisseau principal
    """
    def __init__(self, x, y):
        """
            Caractéristiques du vaisseau.(juste un carré pour l'instant)
        """
        self.x = x #Position
        self.y = y
        self.taille = 24

    def get_rect(self):
        """
            Retourne le rectangle de collision centré sur (x, y)
        """
        decal = self.taille // 2 #On se décale pour centrer au milieu du rectangle
        return pygame.Rect(self.x - decal, self.y - decal, self.taille, self.taille)

    def draw(self, surface):
        """
            Affichage du vaisseau (contour blanc, équivalent de pyxel.rectb)
        """
        pygame.draw.rect(surface, (255,255,255), self.get_rect(), 2)

    def move(self, dx, dy):
        """
            Déplacement du vaisseau
        """
        self.x +=  dx
        self.y +=  dy


class Projectile:
    """
        Projectile tiré par le vaisseau
    """
    pass


class Envahisseur:
    """
        Envahisseur ennemi
    """
    pass


class App:
    def __init__(self):
        """
            Initialisation de la fenêtre et des éléments
        """
        pygame.init()
        self.screen = pygame.display.set_mode((LARGEUR, HAUTEUR))
        pygame.display.set_caption("Space Invader - POO")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 36)

        #Pour l'instant toujours vrai
        self.running = True

        # Vaisseau centré en bas
        self.vaisseau = Vaisseau(LARGEUR // 2, HAUTEUR - 60)
        
        # On lance le moteur du jeu
        self.run()

    def update(self):
        """
            Mise à jour des positions et des états.
            Pas d'affichage ici !
        """
        touches = pygame.key.get_pressed()

        # Direction demandée : -1, 0 ou 1 sur chaque axe
        dx = 0
        dy = 0
        if touches[pygame.K_RIGHT]:
            dx += 1
        if touches[pygame.K_LEFT]:
            dx -= 1
        if touches[pygame.K_DOWN]:
            dy += 1
        if touches[pygame.K_UP]:
            dy -= 1

        # On normalise : en diagonale, (1, 1) est plus long que (1, 0).
        # On divise par la longueur pour garder la même vitesse partout.
        longueur = math.sqrt(dx * dx + dy * dy)
        if longueur > 0:
            dx = dx / longueur * VITESSE_VAISSEAU
            dy = dy / longueur * VITESSE_VAISSEAU
            self.vaisseau.move(dx, dy)

    def draw(self):
        """
            On affiche les éléments
        """
        # On remplit le fond avec une couleur
        self.screen.fill((0,0,0))

        # On affiche le vaisseau
        self.vaisseau.draw(self.screen)

        # Rafraîchissement de l'écran Pygame
        pygame.display.flip()

    def run(self):
        """
            Boucle principale du jeu
        """     
        
        while self.running:   
            #Si on clique sur le bouton fermé, on quitte l'app
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            self.update()
            self.draw()
            self.clock.tick(60)  # 60 images par seconde

        pygame.quit()


if __name__ == "__main__":
    App()