import pygame
import math

import config
import system

playerPos = pygame.Vector2(0,0)
playerAngleDeg = 0

def playerMovement():
    global playerAngleDeg
    playerAngleRad = math.radians(playerAngleDeg)
    global playerPos
    keys = pygame.key.get_pressed()

    def moveDirection(angle):
        return pygame.Vector2(math.cos(angle), math.sin(angle))

    if keys[pygame.K_w]:
        playerPos += moveDirection(playerAngleRad) * config.moveSpeed * system.dt
    if keys[pygame.K_s]:
        playerPos += moveDirection(playerAngleRad + math.pi) * config.moveSpeed * system.dt
    if keys[pygame.K_a]:
        playerPos += moveDirection(playerAngleRad + (math.pi / 2)) * config.moveSpeed * system.dt
    if keys[pygame.K_d]:
        playerPos += moveDirection(playerAngleRad + (math.pi * 3 / 2)) * config.moveSpeed * system.dt

    if keys[pygame.K_RIGHT]:
        playerAngleDeg -= config.turnSpeed * system.dt
        if playerAngleDeg <-180: playerAngleDeg = 180
    if keys[pygame.K_LEFT]:
        playerAngleDeg += config.turnSpeed * system.dt
        if playerAngleDeg > 180: playerAngleDeg = -180
