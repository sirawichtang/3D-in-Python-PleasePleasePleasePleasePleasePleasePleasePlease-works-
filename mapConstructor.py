import json
import pygame

with open("map.json", "r") as file:
    data = json.load(file)

class sectorClass:
    def __init__(self, wall, floor, roof):
        self.wall = wall
        self.floor = floor
        self.roof = roof

class wallClass:
    def __init__(self, m, b, rangex, rangey, verticalExeption):
        self.m = m
        self.b = b
        self.rangex = rangex
        self.rangey = rangey
        self.verticalExeption = verticalExeption # for case where m is infinity

# construct a map using nodes to form a line equation
def makeMap():
    sectorArray:list[sectorClass] = []
    for sector in data["Sectors"]:

        wallArray:list[wallClass]  = []
        for wall in sector["Walls"]:
                start = pygame.Vector2(wall["StartPos"][0], wall["StartPos"][1])
                end = pygame.Vector2(wall["EndPos"][0], wall["EndPos"][1])

                dx = (end.x - start.x)
                if dx != 0:
                    m = (end.y - start.y) / dx
                    b = end.y - (m * end.x)

                    wallArray.append(wallClass(m, b, [start.x,end.x] if start.x < end.x else [end.x, start.x], [start.y,end.y] if start.y < end.y else [end.y, start.y], False))
                else:
                    wallArray.append(wallClass(None, None, [start.x,end.x] if start.x < end.x else [end.x, start.x], [start.y,end.y] if start.y < end.y else [end.y, start.y], True))

        sectorArray.append(sectorClass(wallArray, sector["Floor"], sector["Roof"]))

    return sectorArray