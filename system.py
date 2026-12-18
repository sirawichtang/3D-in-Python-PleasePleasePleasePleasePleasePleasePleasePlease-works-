import pygame
screen = pygame.display.set_mode((1600, 900))

dt = None

def isQuit():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return True
