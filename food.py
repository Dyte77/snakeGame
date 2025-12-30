from main import *
import random
import pygame


class food:
    def __init__(self, Snake):
        self.cell = self.newCell(Snake)
        
    def drawFood(self,display):
        x = self.cell[0] + cellSize // 2
        y = self.cell[1] + cellSize // 2
        radius = cellSize //2
        
        pygame.draw.circle( display,(225,55,200),(x,y), radius)
        
    def newCell(self,Snake):
        while True:
            
            x = random.randrange(0,width,cellSize)
            y = random.randrange(0,height,cellSize)
        
            if (x,y) not in Snake:
                return (x,y)
        
    