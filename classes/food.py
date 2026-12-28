import random
import pygame

class Food:
    def __init__(self, screenSZ, color="green"):
        self.radius = 0
        self.val = random.randint(1,100)
        self.position = [random.randint(5,screenSZ-5),random.randint(5,screenSZ-5)]
        self.color = color
        self.expiresIn=30
    def drawSelf(self, screen):
        if self.radius < 5 and self.expiresIn>0:self.radius += 0.25
        if self.expiresIn <= 0:self.radius -= 0.1
        else:self.expiresIn -= 0.025
        return pygame.draw.circle(screen,self.color,self.position,self.radius)


