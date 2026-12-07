from classes.herbivore import Herbivore
#from lib.mlengine import Network
from classes.food import Food
#from pygame import gfxdraw
import numpy as np
import pygame

pygame.init()
pygame.mixer.init()
pygame.mixer.music.load("./music/song2.mp3")
pygame.mixer.music.play()
pygame.mixer.music.set_pos(0)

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
        if len(spawnedFood)<10:
            spawnedFood.append(food_)
    else:
        index = 0
        for i in spawnedFood:
            if i.radius < 5 and i.expiresIn>0:spawnedFood[index].radius += 0.25
            if i.expiresIn <= 0:spawnedFood[index].radius -= 0.1
            else:spawnedFood[index].expiresIn -= 0.025
            pygame.draw.circle(screen,i.color,i.position,i.radius)
            index += 1
        index = 0
        for i in spawnedFood:
            if i.expiresIn <=0 and i.radius<=0: spawnedFood.pop(index); index-=1; continue;
            index += 1

def getFood(i,pos):
    pos = [int(pos[0]),int(pos[1])]
    if pos[0]==int(i.position[0]) and pos[1]==int(i.position[1]):
        res = checkForFoodHerbivoreCollisions(i)
        return []
    if (pos[0]-i.position[0])<0:
        i.position[0] -= (i.speed*10) * dt
    if (pos[1]-i.position[1])<0:
        i.position[1] -= (i.speed*10) * dt
    if (pos[0]-i.position[0])>0:
        i.position[0] += (i.speed*10) * dt
    if (pos[1]-i.position[1])>0:
        i.position[1] += (i.speed*10) * dt
    return [i.position[0], i.position[1]]

def moveToARandomLocation():
    return [np.random.randint(0,30), np.random.randint(0,30)]


def searchForFood(i,angle):
    for j in np.arange(angle-1,angle+1, 0.1):
        h=80
        #x=i.position[0]+np.cos(j)*h
        #y=i.position[1]+np.sin(j)*h

        for height in range(h):
            xin=i.position[0]+np.cos(j)*height
            yin=i.position[1]+np.sin(j)*height
            if xin >= 720: xin=720-1
            if xin < 0: xin=0
            if yin >= 720: yin=720-1
            if yin < 0: yin=0
            cur_pix = screen.get_at((int(xin),int(yin)))
            if cur_pix[:3]==(0, 255, 0):
                return [xin,yin]
            #gfxdraw.pixel(screen,int(xin), int(yin), (255,255,255,255))
    return []
def handleHerbivores(angle):
    index = 0
    for i in spawnedHerbivores:
        # DEAL WITH FOOD ################################################
        if i.hungerLevel<50:
            status = searchForFood(i,angle)
            spawnedHerbivores[index].seesFood = status
            if spawnedHerbivores[index].seesFood != []:
                pos = getFood(i,spawnedHerbivores[index].seesFood)
                if pos == []:
                    spawnedHerbivores[index].hungerLevel = 100
            spawnedHerbivores[index].seesFood = []
        ################################################################
        if i.radius < 10 and i.age<5:spawnedHerbivores[index].radius += 0.25
        if i.age >= 5:spawnedHerbivores[index].radius -= 0.1
        else:spawnedHerbivores[index].age += 0.001
        pygame.draw.circle(screen,i.color,i.position,i.radius)
        pygame.draw.circle(screen,(250,200,152),i.position,i.radius-2)
        index += 1
    index = 0
    for i in spawnedHerbivores:
        if i.age <=0 or i.radius<=0: spawnedHerbivores.pop(index); index-=1; continue;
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
