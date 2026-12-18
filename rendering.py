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