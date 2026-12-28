import random
import pygame

class Food:
    def __init__(self, screenSZ, position):
        self.position=position
        self.reproduction=[]
        self.color="green"
        self.radius=0
        self.timer=0
        self.age=0
    def reproduce(self,dt):
        if self.age >= 2 and self.timer >= 1.82:
            newPlant = [random.randint(self.position[0]-100,self.position[0]+100),random.randint(self.position[1]-100,self.position[1]+100)]
            if newPlant[0]>=715 or newPlant[0]<=5:self.timer=0;return []
            if newPlant[1]>=715 or newPlant[1]<=5:self.timer=0;return []
            if newPlant[0]>self.position[0]+30 or newPlant[0]<self.position[0]-30:
                if newPlant[1]>self.position[1]+30 or newPlant[1]<self.position[1]-30:
                    self.timer = 0
                    return newPlant
            self.timer = 0
        self.timer += dt
        return []
    def drawSelf(self, screen):
        if self.radius < 5 and self.age<10:self.radius += 0.25
        if self.age >= 10:self.radius -= 0.1
        else:self.age += 0.025
        return pygame.draw.circle(screen,self.color,self.position,self.radius)


