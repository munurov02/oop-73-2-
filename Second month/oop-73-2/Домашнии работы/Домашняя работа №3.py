
from abc import ABC, abstractmethod


class Hero(ABC):

    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.__health = health
        self.strength = strength

    def greet(self):
        print(f"Привет, я {self.name}, мой уровень {self.level}")

    def rest(self):
        print(f"{self.name} отдыхает")
        self.__health += 1
        print(f"Здоровье увеличилось на 1")

    @abstractmethod
    def attack(self):
        pass


class Warrior(Hero):

    def attack(self):
        print(f"{self.name} атакует мечом!")
    

class Mage(Hero):

    def attack(self):
        print(f"{self.name} использует магию!")


class Assassin(Hero):

    def attack(self):
        print(f"{self.name} атакует из-под тишка!")


# Создаем героев

warrior = Warrior("Dovakhin", 10, 100, 20)
mage = Mage("Greybeard", 15, 80, 30)
assassin = Assassin("Ezio", 12, 90, 25)


# Вызываем методы

warrior.greet()
warrior.attack()
warrior.rest()

print()

mage.greet()
mage.attack()
mage.rest()

print()

assassin.greet()
assassin.attack()
assassin.rest()
