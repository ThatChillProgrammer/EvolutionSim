from classes.creature import Creature
import random
import pygame

class Herbivore(Creature):
    def __init__(self,screenSZ,spawn):
        super().__init__(color='orange',spawn=spawn)
        self.radiusMax = 10
        self.arrivalThreshold = 10
        self.screenSZ = screenSZ
        self.foodColor = (0,255,0)
        #self.speed = 12
    def __spawn(self):
        if self.radius < 10 and self.age<5 and self.hungerLevel>0:self.radius += 0.25
    def __food(self,screen,dt):
        if self.hungerLevel<50 and self.seesFood == []:
            self.seesFood = super()._search(screen,self.foodColor)
        if self.seesFood != []: 
            self.waypoint = []
            super()._moveTo(self.seesFood,dt,expenditure=12)
            dx,dy = self.position[0]-self.seesFood[0],self.position[1]-self.seesFood[1]
            distanceSquared = dx*dx + dy*dy
            if distanceSquared <= self.arrivalThreshold:self.seesFood = []
        self.searchCooldown -= dt
    def __mating(self,screen,dt):
        if self.hungerLevel>=50 and self.reproductiveDrive>=50 and self.seesMate == []:
            status = super()._search(screen,(255,165,0))
            self.seesMate = status
        if self.seesMate != [] and self.seesFood == []: 
            self.waypoint = []
            super()._moveTo(self.seesMate,dt,12)
            dx,dy = self.position[0]-self.seesMate[0],self.position[1]-self.seesMate[1]
            distanceSquared = dx*dx + dy*dy
            if distanceSquared <= self.arrivalThreshold:self.seesMate = []
    def __wander(self,dt):
        if self.waypoint==[] and self.seesFood==[] and self.seesMate==[]: 
            randomNum1 = random.randint(int(self.position[0]-60),int(self.position[0]+60))
            randomNum2 = random.randint(int(self.position[1]-60),int(self.position[1]+60))
            self.waypoint=[randomNum1,randomNum2]
            screensize = self.screenSZ-self.radius
            if self.waypoint[0]>=screensize: self.waypoint[0]=screensize
            if self.waypoint[0]<=self.radius: self.waypoint[0]=self.radius
            if self.waypoint[1]>=screensize: self.waypoint[1]=screensize
            if self.waypoint[1]<=self.radius: self.waypoint[1]=self.radius
        if self.waypoint!=[] and self.seesFood==[]:
            super()._moveTo(self.waypoint,dt,12)
            dx,dy = self.position[0]-self.waypoint[0],self.position[1]-self.waypoint[1]
            distanceSquared = dx*dx + dy*dy
            if distanceSquared <= self.arrivalThreshold:self.waypoint = []
    def __death(self,dt):
        if self.age >=5: self.radius -= 0.1
        if self.hungerLevel <= 0: self.radius -= 0.03
        else: self.age += dt*0.1

    def setHerbivoresState(self,screen,dt):
        self.__spawn()
        self.__food(screen,dt)
        self.__mating(screen,dt)
        self.__wander(dt)
        self.__death(dt)
        pygame.draw.circle(screen,self.color,self.position,self.radius)
        pygame.draw.circle(screen,(250,200,152),self.position,self.radius-2)
            


