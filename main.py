# IMPORT LIBRARIES/MODULES
import pygame
from controls import *
import moose
import tree

# PYGAME SETTINGS
pygame.init()
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(NAME)

# VARIABLES
BACKGROUND_COLOR = BLUE
FPS = FPS


# CREATE OBJECTS

moose1 = moose.Moose(100, 100, "moose1.png", "moose2.png", True)
snow = pygame.Rect(0, HEIGHT-30, 1275, 30)
x = 1075
trees = []
for i in range (10):
    trees.append(tree.Tree(x))
    x += 350

# DRAW GRAPHICS
def draw_graphics():
    win.fill(BACKGROUND_COLOR)
    moose1.blit(win)
    pygame.draw.rect(win, DARK_W, snow)
    for tr in trees:
        tr.draw(win)
        tr.move(trees)
        tr.collide_with_moose(moose1)
        if tr.x < 0:
            trees.remove(tr)
            trees.append(tree.Tree(WIDTH))
def main():
    clock = pygame.time.Clock()
    run = True
    while run:
        draw_graphics()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
        clock.tick(FPS)
        print(len(trees))
        draw_graphics()
        moose1.jump()
        moose1.duck()
        pygame.display.update()
    pygame.quit()


if __name__ == '__main__':
    main()