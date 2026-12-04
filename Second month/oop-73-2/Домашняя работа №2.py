
import random


# Родительский класс
class Hero:

    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.health = health
        self.strength = strength

    def greet(self):
        print(f"Привет! Я {self.name}")

    def attack(self):
        print(f"{self.name} наносит удар!")

    def rest(self):
        self.health += 20
        print(f"{self.name} отдыхает. Здоровье: {self.health}")


# Класс Warrior
class Warrior(Hero):

    def __init__(self, name, level, health, strength, stamina):
        super().__init__(name, level, health, strength)
        self.stamina = stamina

    def attack(self):
        print(f"{self.name} атакует мечом!")


# Класс Mage
class Mage(Hero):

    def __init__(self, name, level, health, strength, mana):
        super().__init__(name, level, health, strength)
        self.mana = mana

    def attack(self):
        print(f"{self.name} кастует заклинание!")


# Класс Assassin
class Assassin(Hero):

    def __init__(self, name, level, health, strength, stealth):
        super().__init__(name, level, health, strength)
        self.stealth = stealth

    def attack(self):
        print(f"{self.name} атакует из-под тишка!")


# Создаём героев
dovahkiin = Warrior("Довакин", 50, 150, 100, 90)

greybeard = Mage("Седобородый", 100, 200, 120, 150)

assassin = Assassin("Темное Братство", 40, 100, 80, 95)


# Приветствие героев
dovahkiin.greet()
greybeard.greet()
assassin.greet()


# Список героев
heroes = [dovahkiin, greybeard, assassin]


# Начало игры
print("\n=== КАМЕНЬ, НОЖНИЦЫ, БУМАГА ===")

print("Warrior = Камень")
print("Assassin = Ножницы")
print("Mage = Бумага")

choice = input("\nВыберите героя (Warrior / Mage / Assassin): ").lower()


# Проверяем выбор пользователя
if choice == "warrior":
    player = dovahkiin

elif choice == "mage":
    player = greybeard

elif choice == "assassin":
    player = assassin

else:
    print("Неправильный выбор!")
    player = None


# Если пользователь выбрал героя
if player is not None:

    # Случайный выбор противника
    enemy = random.choice(heroes)

    # Чтобы противник не был самим игроком
    while enemy == player:
        enemy = random.choice(heroes)

    print("\nВы выбрали:", player.name)
    print("Противник:", enemy.name)

    # Атаки героев
    player.attack()
    enemy.attack()

    # Определяем победителя
    if player == enemy:
        print("Ничья!")

    elif isinstance(player, Warrior) and isinstance(enemy, Assassin):
        print("Довакин победил!")

    elif isinstance(player, Assassin) and isinstance(enemy, Mage):
        print("Ассасин победил!")

    elif isinstance(player, Mage) and isinstance(enemy, Warrior):
        print("Седобородый победил!")

    else:
        print(enemy.name, "победил!")
