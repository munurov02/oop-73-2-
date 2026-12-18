
import sqlite3

# Подключаемся к базе данных
conn = sqlite3.connect("store.db")

# Создаём курсор для выполнения SQL-команд
cursor = conn.cursor()

# Создаём таблицу товаров
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    quantity INTEGER NOT NULL
)
""")

# Сохраняем изменения
conn.commit()

# Закрываем соединение
conn.close()

print("База данных успешно создана!")


import sqlite3


# Подключение и создание таблицы
def create_database():
    conn = sqlite3.connect("store.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        price REAL NOT NULL,
        quantity INTEGER NOT NULL
    )
    """)

    conn.commit()
    conn.close()


# CREATE — добавление товара
def create_product(name, price, quantity):
    conn = sqlite3.connect("store.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)",
        (name, price, quantity)
    )

    conn.commit()
    conn.close()

    print("Товар успешно добавлен!")


# READ — получение всех товаров
def read_products():
    conn = sqlite3.connect("store.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    print("\nСписок товаров:")
    for product in products:
        print(product)

    conn.close()


# UPDATE — изменение цены товара
def update_product(id, price):
    conn = sqlite3.connect("store.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE products SET price = ? WHERE id = ?",
        (price, id)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Цена товара обновлена!")
    else:
        print("Товар с таким ID не найден.")

    conn.close()


# DELETE — удаление товара
def delete_product(id):
    conn = sqlite3.connect("store.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM products WHERE id = ?",
        (id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Товар удалён!")
    else:
        print("Товар с таким ID не найден.")

    conn.close()


# Запуск программы
if __name__ == "__main__":

    create_database()

    create_product("Ноутбук", 65000, 5)
    create_product("Мышка", 1200, 15)
    create_product("Клавиатура", 2500, 10)

    read_products()

    update_product(1, 70000)

    read_products()

    delete_product(2)

    read_products()
