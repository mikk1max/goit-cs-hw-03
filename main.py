import pg_create_tables
import pg_seed
import mongo_demo
import sys


def show_postgres_info():
    print("\n--- Завдання 1: PostgreSQL ---")
    print("Файл 'queries.sql' містить 14 запитів для тестування.")
    print(
        "Їх можна виконати вручну у SQL-клієнті (наприклад, DBeaver), після створення та заповнення таблиць (опції 1 і 2)."
    )


def main_menu():
    print("\n---------------------------------------")
    print("          ЗАВДАННЯ 1 (PostgreSQL)")
    print("---------------------------------------")
    print("  1. Створити базу даних та таблиці")
    print("  2. Заповнити таблиці даними (Faker)")
    print("  3. Інформація про SQL-запити")
    print("---------------------------------------")
    print("          ЗАВДАННЯ 2 (MongoDB)")
    print("---------------------------------------")
    print("  4. Запустити демонстрацію CRUD-операцій")
    print("---------------------------------------")
    print("")
    print("  0. Вихід")
    print("=======================================")

    choice = input("Ваш вибір -> ")
    return choice


if __name__ == "__main__":
    while True:
        choice = main_menu()

        if choice == "1":
            print("\n*** ЗАПУСК: Створення таблиць PostgreSQL ***")
            pg_create_tables.create_db_and_tables()
            print("*** ЗАВЕРШЕНО: Створення таблиць PostgreSQL ***")

        elif choice == "2":
            print("\n*** ЗАПУСК: Заповнення таблиць PostgreSQL ***")
            pg_seed.seed_data()
            print("*** ЗАВЕРШЕНО: Заповнення таблиць PostgreSQL ***")

        elif choice == "3":
            show_postgres_info()

        elif choice == "4":
            print("\n*** ЗАПУСК: Демонстрація MongoDB CRUD ***")
            mongo_demo.run_mongo_demo()
            print("*** ЗАВЕРШЕНО: Демонстрація MongoDB CRUD ***")

        elif choice == "0":
            print("\nДо побачення! 🚀")
            sys.exit()

        else:
            print("\n[Помилка] Невірний вибір. Будь ласка, введіть число від 0 до 4.")
