
rates = {
    "KGS": 1,
    "USD": 89,
    "EUR": 96,
    "RUB": 1.2
}


class Money:

    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def convert_to_kgs(self):
        return self.amount * rates[self.currency]

    def __add__(self, other):
        result = self.convert_to_kgs() + other.convert_to_kgs()
        return Money(result, "KGS")

    def __sub__(self, other):
        result = self.convert_to_kgs() - other.convert_to_kgs()
        return Money(result, "KGS")

    def __mul__(self, number):
        result = self.amount * number
        return Money(result, self.currency)

    def __truediv__(self, number):
        result = self.amount / number
        return Money(result, self.currency)

    def __str__(self):
        return f"{self.amount} {self.currency}"


money1 = Money(100, "USD")
money2 = Money(5000, "KGS")

print("Сложение:", money1 + money2)зш
print("Вычитание:", money1 - money2)
print("Умножение:", money1 * 3)
print("Деление:", money1 / 2)
print("Конвертация:", money1.convert_to_kgs(), "KGS")
