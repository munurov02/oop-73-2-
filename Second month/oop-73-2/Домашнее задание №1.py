
class Hero:
    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.health = health
        self.strength = strength

    def greet(self):
        print(f"Привет, я {self.name}, мой уровень {self.level}")

    def attack(self):
        print(f"{self.name} наносит удар!")
        self.strength -= 1

    def rest(self):
        print(f"{self.name} отдыхает...")
        self.health += 1


hero1 = Hero("Dovakhin", 5, 100, 20)
hero2 = Hero("Alduin", 10, 150, 30)


while True:
    print("--- ВЫБЕРИ ГЕРОЯ ---")
    print("1 - Dovakhin")
    print("2 - Alduin")
    print("0 - Выход")

    choice = input("Выбери героя: ")

    if choice == "0":
        print("Игра завершена!")
        break

    elif choice == "1":
        hero = hero1

    elif choice == "2":
        hero = hero2

    else:
        print("Неверный выбор!")
        continue

    hero.greet()

    print("1 - Атаковать")
    print("2 - Отдыхать")
    print("3 - Посмотреть характеристики")

    action = input("Выбери действие: ")

    if action == "1":
        hero.attack()

    elif action == "2":
        hero.rest()

    elif action == "3":
        print("Здоровье:", hero.health)
        print("Сила:", hero.strength)

    else:
        print("Неверное действие!")

    print("Текущие характеристики:")
    print("Здоровье:", hero.health)
    print("Сила:", hero.strength)
