import os

# Настройка кодировки для Windows, чтобы избежать ошибок с русскими буквами
os.environ['PGCLIENTENCODING'] = 'UTF8'

import csv
import psycopg


def load_data():
    print("Начинаем подключение к базе данных...")

    try:
        # Подключаемся (обратите внимание на порт 5433, который мы нашли в DBeaver)
        conn = psycopg.connect(
            dbname="north",
            user="postgres",
            password="1234",  # Ваш пароль
            host="127.0.0.1",
            port="5433"
        )

        cursor = conn.cursor()
        print("Подключение успешно!")

        # 1. Очищаем таблицы перед заполнением
        print("Очищаем старые данные...")
        cursor.execute("TRUNCATE TABLE orders, employees, customers RESTART IDENTITY CASCADE;")

        # 2. Загрузка customers
        print("Загружаем данные в таблицу customers...")
        with open('north_data/customers_data.csv', 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            next(reader)  # Пропускаем заголовок
            for row in reader:
                cursor.execute(
                    "INSERT INTO customers (customer_id, company_name, contact_name) VALUES (%s, %s, %s)",
                    row
                )

        # 3. Загрузка employees
        print("Загружаем данные в таблицу employees...")
        with open('north_data/employees_data.csv', 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            next(reader)  # Пропускаем заголовок
            for row in reader:
                cursor.execute(
                    "INSERT INTO employees (employee_id, first_name, last_name, title, birth_date, notes) VALUES (%s, %s, %s, %s, %s, %s)",
                    row
                )

        # 4. Загрузка orders (ЗДЕСЬ 5 КОЛОНОК, включая ship_city)
        print("Загружаем данные в таблицу orders...")
        with open('north_data/orders_data.csv', 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            next(reader)  # Пропускаем заголовок
            for row in reader:
                cursor.execute(
                    "INSERT INTO orders (order_id, customer_id, employee_id, order_date, ship_city) VALUES (%s, %s, %s, %s, %s)",
                    row
                )

        # Сохраняем изменения и закрываем соединение
        conn.commit()
        cursor.close()
        conn.close()

        print("===============================")
        print("🎉 Данные успешно загружены в базу данных!")

    except Exception as e:
        print("\n❌ ПРОИЗОШЛА ОШИБКА:")
        print(e)


if __name__ == "__main__":
    load_data()