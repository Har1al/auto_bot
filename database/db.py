import sqlite3

from environs import Env
from dataclasses import dataclass

env = Env()
env.read_env()

def get_connection():
    return sqlite3.connect(env('DB_NAME'))

def add_user(tg_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(f'INSERT OR IGNORE INTO user (telegram_id) VALUES ({tg_id})')
    conn.commit()
    conn.close()

def add_car(name, price, info, mileage, link):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO car (name, price, info, mileage, link)
        VALUES (?, ?, ?, ?, ?)
    """, (name, price, info, mileage, link))
    conn.commit()

    car_id = cursor.lastrowid  # <-- id только что вставленного автомобиля
    conn.close()

    return car_id

def add_to_basket(telegram_id: int, car_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM user WHERE telegram_id = ?", (telegram_id,))
    user = cursor.fetchone()
    if not user:
        print(f"Пользователь {telegram_id} не найден ❌")
        conn.close()
        return
    user_id = user[0]

    cursor.execute("INSERT INTO basket (user_id, car_id) VALUES (?, ?)", (user_id, car_id))
    conn.commit()
    conn.close()

def get_user_basket(telegram_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            car.id,
            car.name,
            car.price,
            car.info,
            car.mileage,
            car.link
        FROM basket
        JOIN user ON basket.user_id = user.id
        JOIN car ON basket.car_id = car.id
        WHERE user.telegram_id = ?
    """, (telegram_id,))

    cars = cursor.fetchall()
    conn.close()

    return cars

def remove_from_basket(telegram_id: int, car_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM user WHERE telegram_id = ?",
        (telegram_id,)
    )
    user = cursor.fetchone()

    if not user:
        print(f"Пользователь {telegram_id} не найден ❌")
        conn.close()
        return False

    user_id = user[0]

    cursor.execute("""
        DELETE FROM basket
        WHERE user_id = ? AND car_id = ?
    """, (user_id, car_id))

    conn.commit()
    conn.close()

    return True