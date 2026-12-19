import pygame
import system

pygame.init()
pygame.font.init()

# Camera setting
mapZoom = 1
mapOffsets = pygame.Vector2(0, 0)

# Player setting
moveSpeed = 100
turnSpeed = 30