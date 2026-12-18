import pygame
import config
import system

playerPos = pygame.Vector2(0,0)

def playerMovement():
    keys = pygame.key.get_pressed()

    if keys[pygame.K_w]:
        playerPos.y += config.moveSpeed * system.dt
    if keys[pygame.K_s]:
        playerPos.y -= config.moveSpeed * system.dt
    if keys[pygame.K_a]:
        playerPos.x -= config.moveSpeed * system.dt
    if keys[pygame.K_d]:
        playerPos.x += config.moveSpeed * system.dt

    if keys[pygame.K_RIGHT]:
        None
    if keys[pygame.K_LEFT]:
        None