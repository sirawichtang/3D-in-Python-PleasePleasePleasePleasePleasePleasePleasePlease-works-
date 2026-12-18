import pygame
import system
import json
import config
import player

def render(base):
    center = pygame.Vector2(config.width / 2, config.height / 2)
    mapRelative = (base - config.mapOffsets) * config.mapZoom
    return pygame.Vector2(
        center.x + mapRelative.x,
        center.y - mapRelative.y,
    )

# with open("map.json", "r") as file:
#     data = json.load(file)

# def renderMap():
#     for sector in data["Sectors"]:
#         for wall in sector["Walls"]:
#             start = pygame.Vector2(wall["StartPos"][0], wall["StartPos"][1])
#             end = pygame.Vector2(wall["EndPos"][0], wall["EndPos"][1])

#             # Display the node position
#             font = pygame.font.SysFont('Comic Sans MS', 16)
            
#             nodeCordsText = font.render(str(start), False, "White") # This is re drawing over the "end" text position. Slight performance effect, but it should be fine for now
#             system.screen.blit(nodeCordsText, render(start))

#             nodeCordsText = font.render(str(end), False, "White")
#             system.screen.blit(nodeCordsText, render(end))

#             # Draw line between nodes
#             pygame.draw.line(system.screen, "red", render(start), render(end))

#             # Player
#             pygame.draw.circle(system.screen, "blue", render(player.playerPos), 5)


# REWRITE LATER
def renderEquation(map):
    import math

    centerX = config.width / 2
    centerY = config.height / 2
    zoom = config.mapZoom
    offsetX = config.mapOffsets.x
    offsetY = config.mapOffsets.y
    screenWidth = system.screen.get_width()
    screenHeight = system.screen.get_height()
    lineColor = pygame.Color("red")

    for sector in map:
        for wall in sector.wall:
            minX, maxX = sorted(wall.rangex)
            minY, maxY = sorted(wall.rangey)

            if wall.verticalExeption:
                x = minX
                screenX = round(centerX + (x - offsetX) * zoom)
                screenY1 = centerY - (minY - offsetY) * zoom
                screenY2 = centerY - (maxY - offsetY) * zoom
                if 0 <= screenX < screenWidth:
                    for screenY in range(
                        max(0, math.ceil(min(screenY1, screenY2))),
                        min(screenHeight - 1, math.floor(max(screenY1, screenY2))) + 1,
                    ):
                        system.screen.set_at((screenX, screenY), lineColor)
                        pygame.display.flip()
            elif abs(wall.m) <= 1:
                screenX1 = centerX + (minX - offsetX) * zoom
                screenX2 = centerX + (maxX - offsetX) * zoom
                for screenX in range(
                    max(0, math.ceil(min(screenX1, screenX2))),
                    min(screenWidth - 1, math.floor(max(screenX1, screenX2))) + 1,
                ):
                    x = (screenX - centerX) / zoom + offsetX
                    y = wall.m * x + wall.b
                    if minX <= x <= maxX and minY <= y <= maxY:
                        screenY = round(centerY - (y - offsetY) * zoom)
                        if 0 <= screenY < screenHeight:
                            system.screen.set_at((screenX, screenY), lineColor)
                            pygame.display.flip()
            else:
                screenY1 = centerY - (minY - offsetY) * zoom
                screenY2 = centerY - (maxY - offsetY) * zoom
                for screenY in range(
                    max(0, math.ceil(min(screenY1, screenY2))),
                    min(screenHeight - 1, math.floor(max(screenY1, screenY2))) + 1,
                ):
                    y = (centerY - screenY) / zoom + offsetY
                    if minY <= y <= maxY:
                        x = (y - wall.b) / wall.m
                        screenX = round(centerX + (x - offsetX) * zoom)
                        if minX <= x <= maxX and 0 <= screenX < screenWidth:
                            system.screen.set_at((screenX, screenY), lineColor)
                            pygame.display.flip()
            pygame.draw.circle(system.screen, "blue", render(player.playerPos), 5)