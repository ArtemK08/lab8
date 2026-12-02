import sqlite3
import os

# Шлях до файлу бази даних поруч із поточним скриптом
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "autosalon.db")


def main():
    conn = None
    try:
        # Встановлення з'єднання з бази даних «Автосалон» 
        conn = sqlite3.connect(DB_PATH)
        print(f"Успішно підключено до бази даних: {DB_PATH}")
        cur = conn.cursor()

        # Очищення таблиць перед демонстрацією, щоб при повторних запусках дані не дублювались
        cur.execute("DROP TABLE IF EXISTS cars;")

        # Створення таблиці cars з різними типами даних та PRIMARY KEY
        create_table_query = """
        CREATE TABLE IF NOT EXISTS cars (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            brand VARCHAR(100) NOT NULL,
            model VARCHAR(100) NOT NULL,
            release_year INTEGER NOT NULL,
            price REAL NOT NULL
        );
        """
        cur.execute(create_table_query)
        conn.commit()
        print("Таблицю 'cars' успішно створено.\n")

        # Вставка 5 рядків даних
        insert_query = """
        INSERT INTO cars (brand, model, release_year, price)
        VALUES (?, ?, ?, ?);
        """
        cars_data = [
            ("Ford", "Escape Titanium", 2020, 21500.00),
            ("Hyundai", "Tucson Limited", 2021, 25800.00),
            ("Toyota", "Camry", 2022, 29400.00),
            ("Volkswagen", "Tiguan", 2019, 19200.00),
            ("Audi", "Q5", 2023, 44500.00),
            ("BMW", "X3", 2018, 24000.00)
        ]
        cur.executemany(insert_query, cars_data)
        conn.commit()
        print(f"Додано записів: {cur.rowcount}\n")

        # Допоміжна функція для виведення поточного стану таблиці
        def print_cars(title, rows):
            print(f"--- {title} ---")
            for row in rows:
                print(f"ID: {row[0]} | {row[1]} {row[2]} | Рік: {row[3]} | Ціна: ${row[4]:,.2f}")
            print("-" * 55 + "\n")

        #  Вибірка всіх даних з таблиці
        cur.execute("SELECT * FROM cars;")
        print_cars("Усі автомобілі в автосалоні", cur.fetchall())

        #  Оновлення даних за умовою (знижка на Ford Escape)
        update_query = "UPDATE cars SET price = ? WHERE brand = ? AND model = ?;"
        cur.execute(update_query, (20500.00, "Ford", "Escape Titanium"))
        conn.commit()
        print(f"Оновлено ціну для Ford Escape (змінено рядків: {cur.rowcount}).")

        #  Видалення даних за умовою (видаляємо авто старіші за 2019 рік)
        delete_query = "DELETE FROM cars WHERE release_year < ?;"
        cur.execute(delete_query, (2019,))
        conn.commit()
        print(f"Видалено застарілі моделі до 2019 року (видалено рядків: {cur.rowcount}).\n")

        #  Вибірка за умовою та сортування за ціною за зростанням
        select_filtered_query = """
        SELECT * FROM cars
        WHERE release_year >= ?
        ORDER BY price ASC;
        """
        cur.execute(select_filtered_query, (2020,))
        print_cars("Автомобілі від 2020 року (відсортовані за ціною)", cur.fetchall())

        cur.close()

    except sqlite3.Error as error:
        print(f"Помилка при роботі з SQLite: {error}")

    finally:
        if conn is not None:
            conn.close()
            print("З'єднання з базою даних закрито.")


if __name__ == "__main__":
    main()
