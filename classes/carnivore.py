from classes.creature import Creature
import pygame

class Carnivore(Creature):
    def __init__(self,screenSZ,spawn):
        super().__init__(color='red',spawn=spawn)
        self.arrivalThreshold = 20
        self.foodColor = (255,165,0)
        self.screenSZ = screenSZ
        self.radiusMax = 20
        #self.speed = 12
    def setCarnivoreState(self,screen,dt):
        self._spawn(self.radiusMax)
        self._food(screen,dt,self.arrivalThreshold,self.foodColor)
        self._mating(screen,dt,self.arrivalThreshold,(255,0,0))
        self._wander(dt,self.screenSZ,self.arrivalThreshold)
        self._death(dt)
        pygame.draw.circle(screen,self.color,self.position,self.radius)
        pygame.draw.circle(screen,(255,95,95),self.position,self.radius-2)
            


