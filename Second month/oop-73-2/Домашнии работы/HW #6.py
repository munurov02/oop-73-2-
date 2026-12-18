# 1 Задание
from faker import Faker

fake = Faker("ru_RU")

name = fake.name()
email = fake.email()
address = fake.address()

print("Информация о пользователе")
print("-------------------------")
print("Имя:", name)
print("Email:", email)
print("Адрес:", address)


# Задача Two Sum

nums = [2, 7, 11, 15]

target = 9

for i in range(len(nums)):
    for j in range(i + 1, len(nums)):

        if nums[i] + nums[j] == target:

            print([i, j])
