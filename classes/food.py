import random

class Food:
    def __init__(self, screenSZ):
        self.radius = 0
        self.val = random.randint(1,100)
        self.position = [random.randint(5,screenSZ-5),random.randint(5,screenSZ-5)]
        self.color = "green"
        self.expiresIn=8

