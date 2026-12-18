from classes.herbivore import Herbivore
#from lib.mlengine import Network
from classes.food import Food
#from pygame import gfxdraw
import numpy as np
import pygame

pygame.init()
pygame.mixer.init()
pygame.mixer.music.load("./music/song2.mp3")
#pygame.mixer.music.play()
#pygame.mixer.music.set_pos(0)

screen = pygame.display.set_mode((720, 720))
clock = pygame.time.Clock()
running = True
dt = 0

spawnedFood = []
spawnedHerbivores = []
for i in range(4):
    herbivore = Herbivore(screenSZ=720)
    spawnedHerbivores.append(herbivore)

def handleFood():
    for i in range(10):
        food_ = Food(screenSZ=720)
        if len(spawnedFood)<10:spawnedFood.append(food_)
    else:
        index = 0
        for i in spawnedFood:i.drawSelf(screen)
        for i in spawnedFood:
            if i.expiresIn <=0 and i.radius<=0: spawnedFood.pop(index); index-=1; continue;
            index += 1


def moveToARandomLocation():
    return [np.random.randint(0,30), np.random.randint(0,30)]


def handleHerbivores(angle):
    for i in spawnedHerbivores:
        i.setHerbivoresState(angle,screen,dt)
        pygame.draw.circle(screen,i.color,i.position,i.radius)
        pygame.draw.circle(screen,(250,200,152),i.position,i.radius-2)
    index = 0
    for i in spawnedHerbivores:
        if i.state=="dead": spawnedHerbivores.pop(index); index-=1; continue;
        index += 1

def checkForFoodHerbivoreCollisions(i):
    index = 0
    for j in spawnedFood:
        distance = np.sqrt((i.position[0]-j.position[0])**2+(i.position[1]-j.position[1])**2)
        if distance < i.radius:
            spawnedFood.pop(index)
            return True
        index+=1
    return False


angle = 0
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill("black")

    handleFood()
    handleHerbivores(angle)



    angle += 0.025
    pygame.display.flip()
    dt = clock.tick(60) / 1000

pygame.quit()
