import pygame
import controls
import random
class Tree:
    def __init__(self, x):
        self.large = random.choice((True, False))
        self.number = random.choice((1, 2, 3))
        self.x = x
        if self.large == True:
            self.y = 470
            self.distance = 50
            self.size = controls.LARGE
        else:
            self.x += 25
            self.y = 520
            self.distance = 25
            self.size = controls.SMALL
        self.speed = 3
        self.rect1 = pygame.Rect((self.x, self.y), self.size)
    def draw(self, win):
        pygame.draw.rect(win, controls.BLACK, self.rect1)
    def move(self, trees):
        self.x -= self.speed
        self.rect1.x = self.x
        self.speed += 0.001
    def collide_with_moose(self, moose):
        if self.rect1.colliderect(moose.rect):
            pygame.quit()