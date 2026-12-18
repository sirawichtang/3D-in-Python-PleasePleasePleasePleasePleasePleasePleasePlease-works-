import pygame
import system

pygame.init()
pygame.font.init()

width = system.screen.get_width()
height = system.screen.get_height()

# Camera setting
mapZoom = 1
mapOffsets = pygame.Vector2(0, 0)

# Player setting
moveSpeed = 100
turnSpeed = 0.5