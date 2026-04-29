from ecosystem import Ecosystem
from organism import Organism
from fights import Fights


def main():
    eco = Ecosystem()
    rabbit = Organism("Заяц", 20)
    fox = Organism("Лиса", 30)
    rabbit_fighter = Fights(rabbit)
    fox_fighter = Fights(fox)

    eco.add_organism(rabbit)
    eco.add_organism(fox)

    eco.simulate_day()

    choice = input('Хочешь ли ты отправить в бой своего животного? Да/Нет ')
    while choice.lower() != 'нет':
        select = input('Выбери кого хочешь отправить в бой: fox/rabbit ')
        if select.lower() == 'fox':
            fox_fighter.start_fight()
        elif select.lower() == 'rabbit':
            rabbit_fighter.start_fight()
        choice = input('Хочешь ли ты отправить в бой своего животного? Да/Нет ')


if __name__ == "__main__":
    main()
