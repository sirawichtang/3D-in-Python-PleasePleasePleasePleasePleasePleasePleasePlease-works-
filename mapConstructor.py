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
    def __init__(self, a, b, k,  rangex, rangey):
        self.a = a
        self.b = b
        self.k = k
        self.rangex = rangex
        self.rangey = rangey

# construct a map using nodes to form a line equation
def makeMap():
    sectorArray:list[sectorClass] = []
    for sector in data["Sectors"]:

        wallArray:list[wallClass]  = []
        for wall in sector["Walls"]:
                start = pygame.Vector2(wall["StartPos"][0], wall["StartPos"][1])
                end = pygame.Vector2(wall["EndPos"][0], wall["EndPos"][1])

                a = end.y - start.y
                b = start.x - end.x
                k = a * start.x + b * start.y
                wallArray.append(wallClass(a, b, k, 
                                            [start.x, end.x] if start.x < end.x else [end.x, start.x],
                                            [start.y, end.y] if start.y < end.y else [end.y, start.y]))

        sectorArray.append(sectorClass(wallArray, sector["Floor"], sector["Roof"]))

    return sectorArray