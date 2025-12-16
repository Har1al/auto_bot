import sqlite3

# Создаём базу данных (файл sqlite)
conn = sqlite3.connect("bot_db.sqlite")
cursor = conn.cursor()

# Таблица пользователей
cursor.execute("""
CREATE TABLE IF NOT EXISTS user (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    telegram_id INTEGER UNIQUE
)
""")

# Таблица автомобилей
cursor.execute("""
CREATE TABLE IF NOT EXISTS car (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price INTEGER,
    info TEXT,
    mileage TEXT,
    link TEXT
)
""")

# Таблица корзины
cursor.execute("""
CREATE TABLE IF NOT EXISTS basket (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    car_id INTEGER,
    FOREIGN KEY (user_id) REFERENCES user(id),
    FOREIGN KEY (car_id) REFERENCES car(id)
)
""")

conn.commit()
conn.close()
print("База данных создана ✅")
