from classes.herbivore import Herbivore
from classes.food import Food
import numpy as np
import random
import pygame

pygame.init()
pygame.mixer.init()
pygame.mixer.music.load("./music/song2.mp3")
#pygame.mixer.music.play()
#pygame.mixer.music.set_pos(10)

screen = pygame.display.set_mode((720, 720))
clock = pygame.time.Clock()
running = True
dt = 0

spawnedFood = []
spawnedHerbivores = []
for i in range(10):
    herbivore = Herbivore(screenSZ=720,spawn=[random.randint(10,720-10),random.randint(10,720-10)])
    herbivore.reproductiveDrive = 100
    spawnedHerbivores.append(herbivore)


def handleFood():
    for i in range(20):
        food_ = Food(screenSZ=720)
        if len(spawnedFood)<20:spawnedFood.append(food_)
    index = 0
    for i in spawnedFood:i.drawSelf(screen)
    for i in spawnedFood:
        if i.expiresIn <=0 and i.radius<=0: spawnedFood.pop(index); index-=1; continue;
        index += 1

def handleHerbivores(angle):
    for i in spawnedHerbivores:
        i.setHerbivoresState(angle,screen,dt)
        if i.seesFood!=[]:
            checkForFoodHerbivoreCollisions(i)
        if i.seesMate!=[]:
            checkForHerbivoreCollisions(i)
    index = 0
    for i in spawnedHerbivores:
        if i.radius<=0: spawnedHerbivores.pop(index); index-=1; continue;
        index += 1

def checkForFoodHerbivoreCollisions(i):
    index = 0
    for j in spawnedFood:
        distance = np.sqrt((i.position[0]-j.position[0])**2+(i.position[1]-j.position[1])**2)
        if distance < i.radius:
            spawnedFood.pop(index)
            i.hungerLevel = 100
            i.reproductiveDrive += 50
            return True
        index+=1
    return False

def checkForHerbivoreCollisions(i):
    for j in spawnedHerbivores:
        if i==j: 
            continue
        distance = np.sqrt((i.position[0]-j.position[0])**2+(i.position[1]-j.position[1])**2)
        if distance < i.radius+10 and j.reproductiveDrive>=50:
            herbivore = Herbivore(screenSZ=720,spawn=[i.seesMate[0],i.seesMate[1]])
            spawnedHerbivores.append(herbivore)
            i.hungerLevel -= 10
            i.reproductiveDrive = 0
            j.hungerLevel -= 10
            j.reproductiveDrive = 0
            print("mated")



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
