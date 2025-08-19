import pygame
import controls
class Moose:
    def __init__(self, x, y, image, image2, is_ws):
        self.x = x
        self.y = y
        self.place_x = controls.WIDTH//2-self.x//2
        self.place_y = controls.HEIGHT-self.y-30
        self.image = image
        self.image2 = image2
        self.up = 20
        self.moose = pygame.image.load(self.image)
        self.moose = pygame.transform.scale(self.moose, (self.x, self.y))
        self.moose_j = pygame.image.load(self.image2)
        self.moose = pygame.transform.scale(self.moose, (self.x, self.y))
        self.movement = {"up": pygame.K_UP, "down": pygame.K_DOWN}
        if is_ws:
            self.movement = {"up": pygame.K_SPACE, "down": pygame.K_DOWN}
        self.rect = pygame.Rect((self.place_x, self.place_y), (self.x, self.y))
    def blit(self, win):
        win.blit(self.moose, (self.place_x, self.place_y))
    def jump(self):
        keys = pygame.key.get_pressed()
        if keys[self.movement["up"]]:
            self.start = True
            if self.start:
                self.moose = pygame.transform.scale(self.moose_j, (self.x, self.y))
                self.place_y -= self.up
                self.up -= 1
                if self.up < -20:
                    self.up = 20
                    self.start = False
        else:
            if self.place_y <= controls.HEIGHT-self.y-30:
                self.start = False
                self.up = 20
                self.place_y = controls.HEIGHT-self.y-30
                #self.moose = pygame.image.load(self.image)
                self.moose = pygame.transform.scale(self.moose, (self.x, self.y))
        self.rect = pygame.Rect((self.place_x, self.place_y), controls(self.x, self.y))

    def duck(self):
        keys = pygame.key.get_pressed()
        if keys[self.movement["down"]]:
            self.start = True
            self.y = 50
            if self.start:
                self.moose = pygame.transform.scale(self.moose_j, (self.x, self.y))
                if self.place_y >= controls.HEIGHT-self.y-30:
                    self.start = False
                    self.y = 100
                    self.place_y = controls.HEIGHT-self.y-30
            #self.moose = pygame.image.load(self.image)
            self.moose = pygame.transform.scale(self.moose, (self.x, self.y))
        self.rect = pygame.Rect((self.place_x, self.place_y), (self.x, self.y))

