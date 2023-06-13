class casino:

    def __init__(self):
        self.score = 0
        self.roulette = ['cerise', 'champignon', 'étoile']
        self.choix = []

    def verification(self):
        occurence = 0
        for i in self.choix:
            if self.choix.count(i) == 2:
                occurence += 1
            elif self.choix.count(i) == 3:
                occurence += 2
        self.score += occurence // 2
        self.choix = []
        return self.score
        
    
    def jouer(self):
        for loop in range(3):
            self.choix.append(random.choice(self.roulette))

        return self.choix, self.verification()