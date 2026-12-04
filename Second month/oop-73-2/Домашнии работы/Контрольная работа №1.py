
from abc import ABC, abstractmethod


# Базовый класс Hero

class Hero(ABC):

    def __init__(self, name, lvl, hp):
        self.name = name
        self.lvl = lvl
        self.hp = hp

    @abstractmethod
    def action(self):
        print(f"{self.name} готов к бою!")


# Дочерний класс MageHero

class MageHero(Hero):

    def __init__(self, name, lvl, hp, mp):
        super().__init__(name, lvl, hp)
        self.mp = mp

    def action(self):
        print(f"Маг {self.name} кастует заклинание! MP: {self.mp}")


# Дочерний класс WarriorHero

class WarriorHero(MageHero):

    def __init__(self, name, lvl, hp):
        super().__init__(name, lvl, hp, 0)

    def action(self):
        print(f"Воин {self.name} рубит мечом! Уровень: {self.lvl}")


# Класс BankAccount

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

    # Магический метод str

    def __str__(self):
        return f"{self.hero.name} | Баланс: {self._balance} SOM"

    # Магический метод add

    def __add__(self, other):
        if type(self.hero) == type(other.hero):
            return self._balance + other._balance
        else:
            raise TypeError("Нельзя сложить счета героев разных классов!")

    # Магический метод __eq__

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return (type(self.hero) == type(other.hero)
                and self.hero.lvl == other.hero.lvl)


# Создаем героев

mage1 = MageHero("Merlin", 50, 100, 150)
mage2 = MageHero("Merlin", 50, 90, 100)

warrior = WarriorHero("Conan", 50, 200)


# Вызываем action()

mage1.action()
warrior.action()


# Создаем банковские счета

acc1 = BankAccount(mage1, 5000, "1234")
acc2 = BankAccount(mage2, 3000, "5678")
acc3 = BankAccount(warrior, 2000, "9999")


# Выводим информацию

print()
print(acc1)
print(acc2)

print("Банк:", acc1.get_bank_name())

print("Бонус за уровень:", acc1.bonus_for_level(), "SOM")


# Проверяем пароль

print()
print("Вход в аккаунт:", acc1.login("1234"))


# Проверяем full_info

print(acc1.full_info)


# Проверяем __add__

print("=== Проверка __add__ ===")

print("Сумма счетов двух магов:", acc1 + acc2)

try:
    print("Сумма мага и воина:", acc1 + acc3)
except TypeError as error:
    print("Ошибка:", error)


# Проверяем __eq__

print("=== Проверка __eq__ ===")

print("Mage1 == Mage2 ?", acc1 == acc2)

print("Mage1 == Warrior ?", acc1 == acc3)
