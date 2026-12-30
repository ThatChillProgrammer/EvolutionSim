import numpy as np
import random

class Creature:
    def __init__(self,color,spawn,screenSZ):
        self.screenSZ = screenSZ
        self.radius = 0
        self.health = 100
        self.speed = 5
        self.hungerLevel = 100
        self.age = 0
        self.reproductiveDrive = 0
        self.fear = 0
        self.color = color
        self.position = spawn
        self.searchCooldown = 1
        self.angles = random.sample([0,1.57,3.14,4.71],k=4)
        self.seesFood = []
        self.seesMate = []
        self.waypoint = []
    def __moveTo(self,foodPosition,dt,expenditure):
        pos = [int(foodPosition[0]),int(foodPosition[1])]
        if (pos[0]-self.position[0])<0:
            self.position[0] -= (self.speed*10) * dt
        if (pos[1]-self.position[1])<0:
            self.position[1] -= (self.speed*10) * dt
        if (pos[0]-self.position[0])>0:
            self.position[0] += (self.speed*10) * dt
        if (pos[1]-self.position[1])>0:
            self.position[1] += (self.speed*10) * dt
        self.hungerLevel -= dt*expenditure
        if self.hungerLevel<0: self.hungerLevel=0
        return [self.position[0], self.position[1]]
    def __search(self,screen,color):
        if self.searchCooldown <= 0.2:
            for j in np.arange(0+self.angles[0],2+self.angles[0], 0.1):
                cosj = np.cos(j)
                sinj = np.sin(j)
                h=180
                for height in range(0,h,5):
                    xin=self.position[0]+cosj*height
                    yin=self.position[1]+sinj*height
                    if xin >= self.screenSZ: break
                    if xin < 0: break
                    if yin >= self.screenSZ: break
                    if yin < 0: break
                    cur_pix = screen.get_at((int(xin),int(yin)))
                    if cur_pix[:3]==color:
                        self.angles.append(self.angles.pop(0))
                        self.searchCooldown = 1
                        return [xin,yin]
            self.angles.append(self.angles.pop(0))
            self.searchCooldown = 1
        return []
    def _spawn(self,radiusMax):
        if self.radius < radiusMax and self.age<5 and self.hungerLevel>0:self.radius += 0.25
    def _food(self,screen,dt,arrivalThreshold,foodColor,expenditure):
        if self.hungerLevel<50 and self.seesFood == []:
            self.seesFood = self.__search(screen,foodColor)
        if self.seesFood != []: 
            self.waypoint = []
            self.__moveTo(self.seesFood,dt,expenditure)
            dx,dy = self.position[0]-self.seesFood[0],self.position[1]-self.seesFood[1]
            distanceSquared = dx*dx + dy*dy
            if distanceSquared <= arrivalThreshold:self.seesFood = []
        self.searchCooldown -= dt
    def _mating(self,screen,dt,arrivalThreshold,colorCode,reproductiveMin,expenditure):
        if self.hungerLevel>=50 and self.reproductiveDrive>=reproductiveMin and self.seesMate == []:
            status = self.__search(screen,colorCode)
            self.seesMate = status
        if self.seesMate != [] and self.seesFood == []: 
            self.waypoint = []
            self.__moveTo(self.seesMate,dt,expenditure)
            dx,dy = self.position[0]-self.seesMate[0],self.position[1]-self.seesMate[1]
            distanceSquared = dx*dx + dy*dy
            if distanceSquared <= arrivalThreshold:self.seesMate = []
    def _wander(self,dt,screenSZ,arrivalThreshold,expenditure):
        if self.waypoint==[] and self.seesFood==[] and self.seesMate==[]: 
            randomNum1 = random.randint(int(self.position[0]-60),int(self.position[0]+60))
            randomNum2 = random.randint(int(self.position[1]-60),int(self.position[1]+60))
            self.waypoint=[randomNum1,randomNum2]
            screensize = screenSZ-self.radius
            if self.waypoint[0]>=screensize: self.waypoint[0]=screensize
            if self.waypoint[0]<=self.radius: self.waypoint[0]=int(self.radius)
            if self.waypoint[1]>=screensize: self.waypoint[1]=screensize
            if self.waypoint[1]<=self.radius: self.waypoint[1]=int(self.radius)
        if self.waypoint!=[] and self.seesFood==[]:
            self.__moveTo(self.waypoint,dt,expenditure)
            dx,dy = self.position[0]-self.waypoint[0],self.position[1]-self.waypoint[1]
            distanceSquared = dx*dx + dy*dy
            if distanceSquared <= arrivalThreshold:self.waypoint = []
    def _death(self,dt):
        if self.age >=5: self.radius -= 0.1
        if self.hungerLevel <= 0: self.radius -= 0.03
        else: self.age += dt*0.1
