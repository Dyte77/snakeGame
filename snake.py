from main import *
import pygame

class Snake:
    def __init__(self):
        self.body = [(80,80),(70,80),(60,80)]
        self.moveTo = (cellSize,0)
        self.grow = False
        
    def move(self):
        head_x, head_y = self.body[0]
        hx, hy = self.moveTo
        tail = (head_x+hx, head_y+hy )
        self.body.insert(0,tail)
        
        if not self.grow:
            self.body.pop()
        else:
            self.grow = False
            
    def direction(self,move_to):
        newDirection = (-self.moveTo[0],-self.moveTo[1])
        if move_to != newDirection:
            self.moveTo = move_to 
            
    def drawSnake(self,display):
        for part in self.body:
            pygame.draw.rect(display,(0,200,80),(part[0],part[1],cellSize,cellSize))
        
    def Grow(self):
        self.grow = True
        
    def snake_contact(self):
        return self.body[0] in self.body[1:]
        

        
    
        
