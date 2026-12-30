from classes.creature import Creature
import pygame

class Herbivore(Creature):
    def __init__(self,screenSZ,spawn):
        super().__init__(color='orange',spawn=spawn)
        self.arrivalThreshold = 10
        self.foodColor = (0,255,0)
        self.screenSZ = screenSZ
        self.radiusMax = 10
        self.speed = 5
    def setHerbivoresState(self,screen,dt):
        self._spawn(self.radiusMax)
        self._food(screen,dt,self.arrivalThreshold,self.foodColor)
        self._mating(screen,dt,self.arrivalThreshold,(255,165,0),50)
        self._wander(dt,self.screenSZ,self.arrivalThreshold)
        self._death(dt)
        pygame.draw.circle(screen,self.color,self.position,self.radius)
        pygame.draw.circle(screen,(250,200,152),self.position,self.radius-2)
            


