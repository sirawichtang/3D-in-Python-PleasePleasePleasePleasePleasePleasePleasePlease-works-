import pygame
import system

pygame.init()
pygame.font.init()

width = system.screen.get_width()
height = system.screen.get_height()

# Camera setting
CamSensitivity = 1
CamZoom = 1
CamOffsets = pygame.Vector2(0, 0)