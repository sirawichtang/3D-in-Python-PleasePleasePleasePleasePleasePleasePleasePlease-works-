import pygame
screen = pygame.display.set_mode((1600, 900), pygame.RESIZABLE)

width = screen.get_width()
height = screen.get_height()

def updateScreenSize():
    global width
    global height
    width = screen.get_width()
    height = screen.get_height()

dt = None

def isQuit():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return True
