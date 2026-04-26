class Juan():
    MAX_HP = 100
    MAX_STAMINA = 3

    def __init__(self):
        self.hp = self.MAX_HP
        self.stamina = self.MAX_STAMINA
        self.level = 1
        self.funds_recovered = 0
        self.gold = 500
        self.funds_recovered = 0


class Enemy():
    MAX_HP = 100
    MAX_STAMINA = 3

    def __init__(self):
        pass

class Fixer(Enemy):
    def __init__(self):
        super().__init__()

class CorruptPolice(Enemy):
    def __init__(self):
        super().__init__()

