import random
class jeu:

    def __init__(self):
        self.fric = 0
        self.choix = []
        self.roulette = ['cerise', 'étoile', 'champignon']
		
    def jouer(self):
        for loop in range(3):
            self.choix.append(random.choice(self.roulette))
        return self.choix, self.verification()

    def verification(self):
        for i in self.choix:
            if self.choix.count(i) == 2:
                self.fric += 1
            elif self.choix.count(i) == 3:
                self.fric += 2
            else:
                self.fric -= 1
        self.choix = []
        return self.fric
