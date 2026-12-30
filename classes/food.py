import numpy as np
import random
import pygame

class Food:
    def __init__(self, screenSZ, position):
        self.screenSZ = screenSZ
        self.position=position
        self.reproduction=[]
        self.color="green"
        self.radius=0
        self.timer=0
        self.age=0
    def reproduce(self,screen,dt):
        if self.age >= 2 and self.timer >= 3:
            newPlant = [random.randint(self.position[0]-100,self.position[0]+100),random.randint(self.position[1]-100,self.position[1]+100)]
            distance = np.sqrt((newPlant[0]-self.position[0])**2+(newPlant[1]-self.position[1])**2)
            if newPlant[0]>=self.screenSZ-self.radius or newPlant[0]<=5:self.timer=0;return []
            if newPlant[1]>=self.screenSZ or newPlant[1]<=5:self.timer=0;return []
            cur_pix = screen.get_at((int(newPlant[0]),int(newPlant[1])))
            if distance > self.radius+30 and cur_pix[:3] != (0,255,0):
                self.timer = 0
                return newPlant
            self.timer = 0
        self.timer += dt
        return []
    def drawSelf(self,screen,dt):
        if self.radius < 5 and self.age<10:self.radius += 0.25
        if self.age >= 10:self.radius -= 0.1
        else:self.age += dt*1.2
        return pygame.draw.circle(screen,self.color,self.position,self.radius)


