import random
import numpy as np
import pygame

class Herbivore:
    def __init__(self,screenSZ):
        self.radius = 0
        self.health = 100
        self.speed = 5
        self.hungerLevel = 49
        self.energy = 100
        self.age = 0
        self.reproductiveDrive = 0
        self.fear = 0
        self.color = 'orange'
        self.position = [random.randint(10,screenSZ-10),random.randint(10,screenSZ-10)]
        self.seesFood = []
        self.state = ""   # Hungry, Thirsty, Mating, Tired 
    def __getFood(self,foodPosition,dt):
        pos = [int(foodPosition[0]),int(foodPosition[1])]
        if pos[0]==int(self.position[0]) and pos[1]==int(self.position[1]):
            #res = checkForFoodHerbivoreCollisions(self)
            print("hi")
            return []
        if (pos[0]-self.position[0])<0:
            self.position[0] -= (self.speed*10) * dt
        if (pos[1]-self.position[1])<0:
            self.position[1] -= (self.speed*10) * dt
        if (pos[0]-self.position[0])>0:
            self.position[0] += (self.speed*10) * dt
        if (pos[1]-self.position[1])>0:
            self.position[1] += (self.speed*10) * dt
        return [self.position[0], self.position[1]]
    def __searchForFood(self,angle,screen):
        for j in np.arange(angle-1,angle+1, 0.1):
            h=80
            #x=i.position[0]+np.cos(j)*h     #y=i.position[1]+np.sin(j)*h
            for height in range(h):
                xin=self.position[0]+np.cos(j)*height
                yin=self.position[1]+np.sin(j)*height
                if xin >= 720: xin=720-1
                if xin < 0: xin=0
                if yin >= 720: yin=720-1
                if yin < 0: yin=0
                cur_pix = screen.get_at((int(xin),int(yin)))
                if cur_pix[:3]==(0, 255, 0):
                    return [xin,yin]
        return []
    def setHerbivoresState(self,angle,screen,dt):
            if self.hungerLevel<50:
                status = self.__searchForFood(angle,screen)
                self.seesFood = status
                if self.seesFood != []:
                    pos = self.__getFood(self.seesFood,dt)
                    if pos == []:
                        self.hungerLevel = 100
                self.seesFood = []
            if self.radius < 10 and self.age<5:self.radius += 0.25
            if self.age >= 5:self.radius -= 0.1
            else:self.age += 0.001
            pygame.draw.circle(screen,self.color,self.position,self.radius)
            pygame.draw.circle(screen,(250,200,152),self.position,self.radius-2)
            if self.age <=0 or self.radius<=0: self.state = "dead"
            if self.radius < 10 and self.age<5:self.radius += 0.25
            if self.age >= 5:self.radius -= 0.1
            else:self.age += 0.001
            


