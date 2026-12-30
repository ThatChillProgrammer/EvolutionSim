from classes.creature import Creature
import pygame

class Herbivore(Creature):
    def __init__(self,screenSZ,spawn):
        super().__init__(color='orange',spawn=spawn,screenSZ=screenSZ)
        self.arrivalThreshold = 10
        self.foodColor = (0,255,0)
        self.expenditure = 10
        self.radiusMax = 10
        self.speed = 6.5
    def setHerbivoresState(self,screen,dt):
        self._spawn(self.radiusMax)
        self._food(screen,dt,self.arrivalThreshold,self.foodColor,self.expenditure)
        self._mating(screen,dt,self.arrivalThreshold,(255,165,0),50, self.expenditure)
        self._wander(dt,self.screenSZ,self.arrivalThreshold,self.expenditure)
        self._death(dt)
        pygame.draw.circle(screen,self.color,self.position,self.radius)
        pygame.draw.circle(screen,(250,200,152),self.position,self.radius-2)
            


