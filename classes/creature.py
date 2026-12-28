import numpy as np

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
        self.seesFood = []
        self.seesMate = []
        self.waypoint = []
    def _moveTo(self,foodPosition,dt):
        pos = [int(foodPosition[0]),int(foodPosition[1])]
        if (pos[0]-self.position[0])<0:
            self.position[0] -= (self.speed*10) * dt
        if (pos[1]-self.position[1])<0:
            self.position[1] -= (self.speed*10) * dt
        if (pos[0]-self.position[0])>0:
            self.position[0] += (self.speed*10) * dt
        if (pos[1]-self.position[1])>0:
            self.position[1] += (self.speed*10) * dt
        self.hungerLevel -= 0.1
        if self.hungerLevel<0: self.hungerLevel=0
        #print(self.hungerLevel, self.position, self.seesFood)
        return [self.position[0], self.position[1]]
    def _searchForFood(self,angle,screen):
        for j in np.arange(angle-1,angle+1, 0.1):
            h=180
            #x=i.position[0]+np.cos(j)*h     #y=i.position[1]+np.sin(j)*h
            cosj = np.cos(j)
            sinj = np.sin(j)
            for height in range(0,h,5):
                xin=self.position[0]+cosj*height
                yin=self.position[1]+sinj*height
                if xin >= 720: continue
                if xin < 0: continue
                if yin >= 720: continue
                if yin < 0: continue
                cur_pix = screen.get_at((int(xin),int(yin)))
                if cur_pix[:3]==(0, 255, 0):
                    return [xin,yin]
        return []
    def _searchForMate(self,angle,screen):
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
                if cur_pix[:3]==(255, 165, 0):
                    return [xin,yin]
        return []
