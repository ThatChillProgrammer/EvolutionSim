import random

class Herbivore:
    def __init__(self,screenSZ):
        self.radius = 0
        self.health = 100
        self.speed = 15
        self.hungerLevel = 49
        self.energy = 100
        self.age = 0
        self.reproductiveDrive = 0
        self.fear = 0
        self.color = 'orange'
        self.position = [random.randint(10,screenSZ-10),random.randint(10,screenSZ-10)]
        self.seesFood = []
        

