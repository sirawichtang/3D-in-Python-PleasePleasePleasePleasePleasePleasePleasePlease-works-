import pygame
import math

import system
import json
import config
import player

rayCount = 1000
fov = 90

def render(base):
    center = pygame.Vector2(config.width / 2, config.height / 2)
    mapRelative = (base - config.mapOffsets) * config.mapZoom
    return pygame.Vector2(
        center.x + mapRelative.x,
        center.y - mapRelative.y,
    )

with open("map.json", "r") as file:
    data = json.load(file)

def renderMap():
    for sector in data["Sectors"]:
        for wall in sector["Walls"]:
            start = pygame.Vector2(wall["StartPos"][0], wall["StartPos"][1])
            end = pygame.Vector2(wall["EndPos"][0], wall["EndPos"][1])

            # Display the node position
            font = pygame.font.SysFont('Comic Sans MS', 16)
            
            nodeCordsText = font.render(str(start), False, "White") # This is re drawing over the "end" text position. Slight performance effect, but it should be fine for now
            system.screen.blit(nodeCordsText, render(start))

            nodeCordsText = font.render(str(end), False, "White")
            system.screen.blit(nodeCordsText, render(end))

            # Draw line between nodes
            pygame.draw.line(system.screen, "red", render(start), render(end))

            # Player
            pygame.draw.circle(system.screen, "blue", render(player.playerPos), 5)

def raycast(wall, origin, rayDirection):
    tolerance = 1e-9 # for floating point issue
    denom = wall.a * rayDirection.x + wall.b * rayDirection.y
    if abs(denom) < tolerance:
        return None # parallel
    d = (wall.k - wall.a * origin.x - wall.b * origin.y) / denom
    if d < 0:
        return None # behind the ray origin
    x = origin.x + rayDirection.x * d
    y = origin.y + rayDirection.y * d
    if (wall.rangex[0] - tolerance <= x <= wall.rangex[1] + tolerance and
        wall.rangey[0] - tolerance <= y <= wall.rangey[1] + tolerance):
        return d
    return None

def renderWorld(map):
    print(player.playerAngleDeg)

    for rays in range(0, rayCount):
            maxDistance = 10000# max ray distance
            leastDistance = maxDistance

            rayAngleDeg = rays / (rayCount / fov)
            rayAngleRadian = math.radians((player.playerAngleDeg + rayAngleDeg - (fov / 2)))
            rayDirection = pygame.Vector2(math.cos(rayAngleRadian), math.sin(rayAngleRadian))

            for sector in map:
                for wall in sector.wall:
                    Distance = raycast(wall, player.playerPos, rayDirection)
                    if Distance == None: continue
                    if Distance < leastDistance: leastDistance = Distance
                
            # pygame.draw.line(system.screen, "yellow", render(player.playerPos), render(player.playerPos + (rayDirection * leastDistance)))

            
            # idk anymore
            if leastDistance == maxDistance : continue
            thing = system.screen.get_width() / fov
            pygame.draw.line(system.screen, "white", pygame.Vector2(system.screen.get_width() - (rayAngleDeg * thing), 450 - 40000/leastDistance), pygame.Vector2(system.screen.get_width() - (rayAngleDeg * thing), 450 + 40000/leastDistance))