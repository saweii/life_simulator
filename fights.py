from random import randint


class Fights:
    def __init__(self, fighter):
        self.amount = 0
        self.fighter = fighter

    def start_fight(self):
        self.fighter.energy -= randint(1, 5)
        if self.fighter.is_alive():
            self.amount += 1
            print(f'{self.fighter.name} победил. Количество выигранных боёв {self.amount}. ')
        else:
            print(f"{self.fighter.name} мёртв.")
