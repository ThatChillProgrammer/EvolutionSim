from classes import carnivore
from classes.herbivore import Herbivore
from classes.carnivore import Carnivore
from classes.food import Food
import numpy as np
import random
import pygame

longestTime = 0
longestSeed = 0
currentTime = 0
currentSeed = 0
averageTime = 0
firstSpeciesExtinct = ""

pygame.init()
pygame.mixer.init()
pygame.mixer.music.load("./music/song2.mp3")
pygame.mixer.music.play()
pygame.mixer.music.set_pos(10)
screenSize = 480
screen = pygame.display.set_mode((screenSize, screenSize))
clock = pygame.time.Clock()
running = True
dt = 0.0167


def handleFood(dt):
    index = 0
    for i in spawnedFood:
        spawnedFood[index].drawSelf(screen,dt)
        reproduce = spawnedFood[index].reproduce(screen,dt)
        if reproduce != [] and len(spawnedFood)<220: spawnedFood.append(Food(screenSZ=screenSize,position=reproduce))
        if spawnedFood[index].age>=10: spawnedFood.pop(index); index-=1; continue;
        index += 1

def handleHerbivores():
    index = 0
    for i in spawnedHerbivores:
        i.setHerbivoresState(screen,dt)
        if i.seesFood!=[]:checkForFoodHerbivoreCollisions(i)
        if i.seesMate!=[]:checkForHerbivoreCollisions(i)
        if spawnedHerbivores[index].radius<=0: 
            spawnedHerbivores.pop(index); 
            index-=1; 
            continue;
        index += 1

def handleCarnivores():
    index = 0
    for i in spawnedCarnivores:
        i.setCarnivoreState(screen,dt)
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
            i.seesFood = []
        index+=1

def checkForFoodCarnivoreCollisions(i):
    index = 0
    for j in spawnedHerbivores:
        distance = np.sqrt((i.position[0]-j.position[0])**2+(i.position[1]-j.position[1])**2)
        if distance <= i.radius+2:
            spawnedHerbivores.pop(index)
            i.hungerLevel = 100
            i.reproductiveDrive += 50
            i.seesFood = []
        index+=1

tempHerbivoreSpawnList = []
def checkForHerbivoreCollisions(i):
    for j in spawnedHerbivores:
        if i==j: continue
        distance = np.sqrt((i.position[0]-j.position[0])**2+(i.position[1]-j.position[1])**2)
        if distance < i.radius+1 and j.reproductiveDrive>=50:
            herbivore = Herbivore(screenSZ=screenSize,spawn=[j.position[0],j.position[1]])
            if (i.age>0.6 and i.age<4) and (j.age>0.6 and j.age<4): tempHerbivoreSpawnList.append(herbivore)
            i.hungerLevel -= 10
            i.reproductiveDrive = 0
            j.hungerLevel -= 10
            j.reproductiveDrive = 0

tempCarnivoreSpawnList = []
def checkForCarnivoreCollisions(i):
    for j in spawnedCarnivores:
        if i==j: continue
        distance = np.sqrt((i.position[0]-j.position[0])**2+(i.position[1]-j.position[1])**2)
        if distance < i.radius and j.reproductiveDrive>=100:
            carnivore = Carnivore(screenSZ=screenSize,spawn=[j.position[0],j.position[1]])
            if (i.age>1 and i.age<4) and (j.age>1 and j.age<4): tempCarnivoreSpawnList.append(carnivore)
            i.hungerLevel -= 10
            j.hungerLevel -= 10
            i.reproductiveDrive = 0
            j.reproductiveDrive = 0


initialNofPlants = 55
initialNofHerbivores = 55
initialNofCarnivores = 7
times = []
for epochs in range(1000):
    peakVals = [55,48,14]
    #Set the random seed for this epoch to ensure reproducibility
    random.seed(currentSeed)

    spawnedFood = []
    spawnedHerbivores = []
    spawnedCarnivores = []

    #Populate the world with herbivores, carnivores, and food
    for i in range(initialNofPlants):
        food_ = Food(screenSZ=screenSize,position=[random.randint(5,screenSize-5),random.randint(5,screenSize-5)])
        spawnedFood.append(food_)
    for i in range(initialNofHerbivores):
        herbivore = Herbivore(screenSZ=screenSize,spawn=[random.randint(10,screenSize-10),random.randint(10,screenSize-10)])
        spawnedHerbivores.append(herbivore)
    for i in range(initialNofCarnivores):
        carnivore = Carnivore(screenSZ=screenSize,spawn=[random.randint(15,screenSize-15),random.randint(15,screenSize-15)])
        spawnedCarnivores.append(carnivore)

    #Run the simulation until all herbivores or carnivores die
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:running = False
        screen.fill("black")
        handleFood(dt)
        handleHerbivores()
        handleCarnivores()
        pygame.display.flip()
        clock.tick(60)
        dt = 0.0167
        currentTime += dt
        if len(spawnedFood)>peakVals[0]:peakVals[0]=len(spawnedFood)
        if len(spawnedHerbivores)>peakVals[1]:peakVals[1]=len(spawnedHerbivores)
        if len(spawnedCarnivores)>peakVals[2]:peakVals[2]=len(spawnedCarnivores)
        for i in tempHerbivoreSpawnList: spawnedHerbivores.append(i)
        for i in tempCarnivoreSpawnList: spawnedCarnivores.append(i)
        tempHerbivoreSpawnList = []
        tempCarnivoreSpawnList = []
        if len(spawnedFood)==0:firstSpeciesExtinct = "Plants";break
        if len(spawnedHerbivores)==0:firstSpeciesExtinct = "Herbivores";break
        if len(spawnedCarnivores)==0:firstSpeciesExtinct = "Carnivores";break

    times.append(currentTime)
    if currentTime>longestTime:longestTime = currentTime; longestSeed = currentSeed
    print(f"========= Epoch: {epochs} =========")
    print(f"Seed: {currentSeed}")
    print(f"Survival Time(s): {int(currentTime)}")
    print(f"Extinct Species: {firstSpeciesExtinct}")

    print(f"\nPlant Population:")
    print(f"Initial: {initialNofPlants}")
    print(f"Peak: {peakVals[0]}")
    print(f"Final:{len(spawnedFood)}\n")

    print(f"Herbivore Population:")
    print(f"Initial: {initialNofHerbivores}")
    print(f"Peak: {peakVals[1]}")
    print(f"Final:{len(spawnedHerbivores)}\n")

    print(f"Carnivore Population:")
    print(f"Initial: {initialNofCarnivores}")
    print(f"Peak: {peakVals[2]}")
    print(f"Final: {len(spawnedCarnivores)}")
    print(f"============================\n")
    firstSpeciesExtinct = ""
    currentTime = 0
    currentSeed += 1

for i in times:averageTime += i
averageTime = averageTime/len(times)
print("Average Time(s):", int(averageTime))
print("Longest Time(s): ",int(longestTime))
print("Best Seed: ",longestSeed)

pygame.quit()

