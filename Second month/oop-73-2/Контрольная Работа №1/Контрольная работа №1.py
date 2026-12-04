from abc import ABC, abstractmethod

    # основной класс героя

class Hero(ABC):

    def __init__(self, name, lvl, hp):
        self.name = name
        self.lvl = lvl
        self.hp = hp

    @abstractmethod
    def action(self):
        print(f"{self.name} готов к бою!")


# Дочерний класс магического героя

class MageHero(Hero):

    def __init__(self, name, lvl, hp, mp):
        super().__init__(name, lvl, hp)
        self.mp = mp

    def action(self):
        print(f"Маг {self.name} кастует заклинание! MP: {self.mp}")
        s


# Дочерний класс воина героя

class WarriorHero(MageHero):

    def __init__(self, name, lvl, hp):
        super().__init__(name, lvl, hp, 0)

    def action(self):
        print(f"Воин {self.name} рубит мечос! Уровень: {self.lvl}")

# Класс Банк акканут

class BankAccount:

    bank_name = "Simba"

    def __init__(self, hero, balance, password):
        self.hero = hero
        self._balance = balance
        self.__password = password

    def login(self, password):
        if password == self.__password:
            return True
        else:
            return False

    @property
    def full_info(self):
        return f"Герой: {self.hero.name}, Уровень: {self.hero.lvl}, Баланс: {self._balance} SOM"

    def get_bank_name(self):
        return self.bank_name

    def bonus_for_level(self):
        return self.hero.lvl * 10

        # Магический метод (str)

    def __str__(self):
        return f"{self.hero.name} | Баланс: {self._balance} SOM"

        # Магический метод (add)

    def __add__(self, other):
        if type(self.hero) == type(other.hero):
            return self._balance + other._balance
        else:
            raise TypeError("Нельзч сложить счета героев разных классов!")












mage1 = MageHero("Harry Pother", 50, 100, 150)
mage2 = MageHero("Dambldor", 50, 90, 100)

warrior = WarriorHero("Dovakhin", 50, 200)

# action()

mage1.action()
warrior.action()