
import sqlite3

#  Подключение к базе данных
conn = sqlite3.connect("cinema.db")
cursor = conn.cursor()

# Создание таблицы users
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
""")

# Создание таблицы movies
cursor.execute("""
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    genre TEXT NOT NULL
)
""")

# Создание таблицы reviews
cursor.execute("""
CREATE TABLE IF NOT EXISTS reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    movie_id INTEGER,
    rating INTEGER CHECK(rating BETWEEN 1 AND 10),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (movie_id) REFERENCES movies(id)
)
""")

# Добавление пользователей
cursor.executemany("""
INSERT INTO users (name)
VALUES (?)
""", [
    ("Амир",),
    ("Азиз",),
    ("Рома",),
    ("Белый",),
    ("Воздух",),
    ("Семпай",)
])

# Добавление фильмов
cursor.executemany("""
INSERT INTO movies (title, genre)
VALUES (?, ?)
""", [
    ("Интерстеллар", "Фантастика"),
    ("Гладиатор", "Боевик"),
    ("Начало", "Триллер"),
    ("Тёмный рыцарь", "Боевик"),
    ("Аватар", "Фантастика")
])

# Добавление отзывов
cursor.executemany("""
INSERT INTO reviews (user_id, movie_id, rating)
VALUES (?, ?, ?)
""", [
    (1, 1, 10),
    (2, 1, 9),
    (3, 1, 8),
    (1, 2, 9),
    (2, 2, 10),
    (4, 2, 8),
    (3, 3, 10),
    (4, 3, 9),
    (5, 4, 10),
    (1, 5, 9),
    (2, 5, 8),
    (6, 5, 10)
])

# Сохраняем изменения
conn.commit()


# JOIN — имя пользователя + фильм + оценка
print("=== ОТЗЫВЫ ПОЛЬЗОВАТЕЛЕЙ ===")

cursor.execute("""
SELECT users.name, movies.title, reviews.rating
FROM reviews
JOIN users ON reviews.user_id = users.id
JOIN movies ON reviews.movie_id = movies.id
""")

reviews = cursor.fetchall()

for review in reviews:
    print(f"Пользователь: {review[0]} | Фильм: {review[1]} | Оценка: {review[2]}")


# LEFT JOIN — все фильмы, даже без отзывов
print("=== ВСЕ ФИЛЬМЫ ===")

cursor.execute("""
SELECT movies.title, reviews.rating
FROM movies
LEFT JOIN reviews ON movies.id = reviews.movie_id
""")

movies = cursor.fetchall()

for movie in movies:
    print(f"Фильм: {movie[0]} | Оценка: {movie[1]}")


# AVG — средняя оценка
print("=== СРЕДНЯЯ ОЦЕНКА ВСЕХ ФИЛЬМОВ ===")

cursor.execute("""
SELECT AVG(rating)
FROM reviews
""")

average = cursor.fetchone()[0]
print(f"Средняя оценка: {average:.2f}")


# MAX максимальная оценка
print("=== МАКСИМАЛЬНАЯ ОЦЕНКА ===")

cursor.execute("""
SELECT MAX(rating)
FROM reviews
""")

maximum = cursor.fetchone()[0]
print(f"Максимальная оценка: {maximum}")


# MIN минимальная оценка
print("=== МИНИМАЛЬНАЯ ОЦЕНКА ===")

cursor.execute("""
SELECT MIN(rating)
FROM reviews
""")

minimum = cursor.fetchone()[0]
print(f"Минимальная оценка: {minimum}")


# 13. Закрытие подключения
conn.close()

print("Работа базыв нных завершена!")
