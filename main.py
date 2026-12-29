from classes import carnivore
from classes.herbivore import Herbivore
from classes.carnivore import Carnivore
from classes.food import Food
import numpy as np
import random
import pygame

pygame.init()
pygame.mixer.init()
pygame.mixer.music.load("./music/song2.mp3")
pygame.mixer.music.play()
pygame.mixer.music.set_pos(10)

screen = pygame.display.set_mode((720, 720))
clock = pygame.time.Clock()
running = True
dt = 0

spawnedFood = []
spawnedHerbivores = []
spawnedCarnivores = []

for i in range(32):
    herbivore = Herbivore(screenSZ=720,spawn=[random.randint(10,720-10),random.randint(10,720-10)])
    spawnedHerbivores.append(herbivore)
for i in range(12):
    carnivore = Carnivore(screenSZ=720,spawn=[random.randint(15,720-15),random.randint(15,720-15)])
    spawnedCarnivores.append(carnivore)
for i in range(50):
    food_ = Food(screenSZ=screen,position=[random.randint(5,720-5),random.randint(5,720-5)])
    spawnedFood.append(food_)

def handleFood(dt):
    index = 0
    for i in spawnedFood:
        spawnedFood[index].drawSelf(screen,dt)
        reproduce = spawnedFood[index].reproduce(screen,dt)
        if reproduce != []: spawnedFood.append(Food(screenSZ=screen,position=reproduce))
        if spawnedFood[index].age>=10: spawnedFood.pop(index); index-=1; continue;
        index += 1

def handleHerbivores(angle):
    index = 0
    for i in spawnedHerbivores:
        i.setHerbivoresState(angle,screen,dt)
        if i.seesFood!=[]:checkForFoodHerbivoreCollisions(i)
        if i.seesMate!=[]:checkForHerbivoreCollisions(i)
        if spawnedHerbivores[index].radius<=0: 
            spawnedHerbivores.pop(index); 
            index-=1; 
            continue;
        index += 1

def handleCarnivores(angle):
    index = 0
    for i in spawnedCarnivores:
        i.setCarnivoreState(angle,screen,dt)
        if i.seesFood!=[]:checkForFoodCarnivoreCollisions(i)
        if i.seesMate!=[]:checkForCarnivoreCollisions(i)
        if spawnedCarnivores[index].radius<=0: 
            spawnedCarnivores.pop(index); 
            index-=1; 
            continue;
        index += 1

def checkForFoodHerbivoreCollisions(i):
    index = 0
    for j in spawnedFood:
        distance = np.sqrt((i.position[0]-j.position[0])**2+(i.position[1]-j.position[1])**2)
        if distance <= i.radius:
            spawnedFood.pop(index)
            i.hungerLevel = 100
            i.reproductiveDrive += 50
        index+=1

def checkForHerbivoreCollisions(i):
    for j in spawnedHerbivores:
        if i==j: continue
        distance = np.sqrt((i.position[0]-j.position[0])**2+(i.position[1]-j.position[1])**2)
        if distance < i.radius+10 and j.reproductiveDrive>=50:
            herbivore = Herbivore(screenSZ=720,spawn=[j.position[0],j.position[1]])
            spawnedHerbivores.append(herbivore)
            i.hungerLevel -= 10
            i.reproductiveDrive = 0
            j.hungerLevel -= 10
            j.reproductiveDrive = 0

def checkForFoodCarnivoreCollisions(i):
    index = 0
    for j in spawnedHerbivores:
        distance = np.sqrt((i.position[0]-j.position[0])**2+(i.position[1]-j.position[1])**2)
        if distance <= i.radius:
            spawnedHerbivores.pop(index)
            i.hungerLevel = 100
            i.reproductiveDrive += 50
        index+=1

def checkForCarnivoreCollisions(i):
    for j in spawnedCarnivores:
        if i==j: continue
        distance = np.sqrt((i.position[0]-j.position[0])**2+(i.position[1]-j.position[1])**2)
        if distance < i.radius+15 and j.reproductiveDrive>=50:
            herbivore = Carnivore(screenSZ=720,spawn=[j.position[0],j.position[1]])
            spawnedCarnivores.append(herbivore)
            i.hungerLevel -= 10
            i.reproductiveDrive = 0
            j.hungerLevel -= 10
            j.reproductiveDrive = 0


angle = 0
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:running = False

    screen.fill("black")
    handleFood(dt)
    handleHerbivores(angle)
    handleCarnivores(angle)
    if angle>=360: angle=0

    angle += 0.025
    pygame.display.flip()
    dt = clock.tick(60) / 1000

pygame.quit()
