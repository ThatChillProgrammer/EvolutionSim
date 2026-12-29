import numpy as np
import random

class Creature:
    def __init__(self,color,spawn):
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
    def _moveTo(self,foodPosition,dt,expendeture):
        pos = [int(foodPosition[0]),int(foodPosition[1])]
        if (pos[0]-self.position[0])<0:
            self.position[0] -= (self.speed*10) * dt
        if (pos[1]-self.position[1])<0:
            self.position[1] -= (self.speed*10) * dt
        if (pos[0]-self.position[0])>0:
            self.position[0] += (self.speed*10) * dt
        if (pos[1]-self.position[1])>0:
            self.position[1] += (self.speed*10) * dt
        self.hungerLevel -= dt*expendeture
        if self.hungerLevel<0: self.hungerLevel=0
        return [self.position[0], self.position[1]]
    def _search(self,screen,color):
        if self.searchCooldown <= 0.2:
            for j in np.arange(0+self.angles[0],2+self.angles[0], 0.1):
                cosj = np.cos(j)
                sinj = np.sin(j)
                h=180
                for height in range(0,h,5):
                    xin=self.position[0]+cosj*height
                    yin=self.position[1]+sinj*height
                    if xin >= 720: break
                    if xin < 0: break
                    if yin >= 720: break
                    if yin < 0: break
                    cur_pix = screen.get_at((int(xin),int(yin)))
                    if cur_pix[:3]==color:
                        self.angles.append(self.angles.pop(0))
                        self.searchCooldown = 1
                        return [xin,yin]
            self.angles.append(self.angles.pop(0))
            self.searchCooldown = 1
        return []
