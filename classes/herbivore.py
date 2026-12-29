from classes.creature import Creature
import numpy as np
import random
import pygame

class Herbivore(Creature):
    def __init__(self,screenSZ,spawn):
        super().__init__(color='orange',spawn=spawn)
        self.screenSZ = screenSZ
    def setHerbivoresState(self,angle,screen,dt):
        #SPAWN
        if self.radius < 10 and self.age<5 and self.hungerLevel>0:self.radius += 0.25
        #SPAWN
        #FOOD
        if self.hungerLevel<50 and self.seesFood == []:
            status = super()._search(screen,(0,255,0))
            self.seesFood = status
        if self.seesFood != []: 
            self.waypoint = []
            super()._moveTo(self.seesFood,dt)
            if [int(self.position[0]),int(self.position[1])] == [int(self.seesFood[0]),int(self.seesFood[1])]: self.seesFood = []
        self.searchCooldown -= dt
        #FOOD
        #mating
        if self.hungerLevel>=50 and self.reproductiveDrive>=100 and self.seesMate == []:
            status = super()._search(screen,(255,165,0))
            self.seesMate = status
        if self.seesMate != [] and self.seesFood == []: 
            self.waypoint = []
            super()._moveTo(self.seesMate,dt)
            if [int(self.position[0]),int(self.position[1])] == [int(self.seesMate[0]),int(self.seesMate[1])]: self.seesMate = []
        #mating
        #RANDOM WALK
        if self.waypoint==[] and self.seesFood==[] and self.seesMate==[]: 
            randomNum1 = random.randint(int(self.position[0]-60),int(self.position[0]+60))
            randomNum2 = random.randint(int(self.position[1]-60),int(self.position[1]+60))
            self.waypoint=[randomNum1,randomNum2]
            if self.waypoint[0]>=710: self.waypoint[0]=710
            if self.waypoint[0]<=10: self.waypoint[0]=10
            if self.waypoint[1]>=710: self.waypoint[1]=710
            if self.waypoint[1]<=10: self.waypoint[1]=10
        if self.waypoint!=[] and self.seesFood==[]:
            super()._moveTo(self.waypoint,dt)
            #distance = np.sqrt((self.waypoint[0]-self.position[0])**2+(self.waypoint[1]-self.position[1])**2)
            #if distance+5 < self.radius: self.waypoint = []
            if [int(self.position[0]),int(self.position[1])] == [int(self.waypoint[0]),int(self.waypoint[1])]: self.waypoint = []
        #RANDOM WALK
        #DEATH
        if self.age >= 5:self.radius -= 0.1
        if self.hungerLevel <= 0: self.radius -= 0.03
        else:self.age += dt*0.225
        #DEATH
        pygame.draw.circle(screen,self.color,self.position,self.radius)
        pygame.draw.circle(screen,(250,200,152),self.position,self.radius-2)
            


