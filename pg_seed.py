import psycopg2
from faker import Faker
import random
import config

NUMBER_USERS = 10
NUMBER_TASKS = 30

fake = Faker()

def get_connection():
    """Встановлює з'єднання з базою даних."""
    try:
        conn = psycopg2.connect(
            dbname=config.PG_DBNAME,
            user=config.PG_USER,
            password=config.PG_PASS,
            host=config.PG_HOST,
            port=config.PG_PORT
        )
        return conn
    except (Exception, psycopg2.DatabaseError) as error:
        print(f"Помилка підключення до PostgreSQL: {error}")
        return None

def seed_users(conn, num_users):
    """Наповнює таблицю users."""
    cur = conn.cursor()
    users = []
    for _ in range(num_users):
        users.append((fake.name(), fake.email()))
    insert_query = "INSERT INTO users (fullname, email) VALUES (%s, %s)"
    cur.executemany(insert_query, users)
    cur.execute("SELECT id FROM users ORDER BY id DESC LIMIT %s", (num_users,))
    user_ids = [row[0] for row in cur.fetchall()]
    cur.close()
    return user_ids

def seed_tasks(conn, user_ids, num_tasks):
    """Наповнює таблицю tasks."""
    cur = conn.cursor()
    cur.execute("SELECT id FROM status")
    status_ids = [row[0] for row in cur.fetchall()]
    if not status_ids:
        print("Помилка: статуси не знайдено.")
        return

    tasks = []
    for _ in range(num_tasks):
        tasks.append((
            fake.catch_phrase(),
            fake.text(max_nb_chars=200),
            random.choice(status_ids),
            random.choice(user_ids)
        ))
    insert_query = "INSERT INTO tasks (title, description, status_id, user_id) VALUES (%s, %s, %s, %s)"
    cur.executemany(insert_query, tasks)
    cur.close()

def seed_data():
    """Головна функція для заповнення бази даних."""
    conn = get_connection()
    if conn is None:
        return

    try:
        cur = conn.cursor()
        cur.execute("TRUNCATE TABLE tasks RESTART IDENTITY CASCADE;")
        cur.execute("TRUNCATE TABLE users RESTART IDENTITY CASCADE;")
        print("Таблиці 'tasks' та 'users' очищено.")
        cur.close()

        user_ids = seed_users(conn, NUMBER_USERS)
        if user_ids:
            seed_tasks(conn, user_ids, NUMBER_TASKS)
            conn.commit()
            print(f"Базу даних успішно заповнено {NUMBER_USERS} користувачами та {NUMBER_TASKS} завданнями.")
        else:
            print("Не вдалося створити користувачів, заповнення завданнями скасовано.")

    except (Exception, psycopg2.DatabaseError) as error:
        print(f"Помилка під час заповнення бази даних: {error}")
        conn.rollback()
    finally:
        if conn is not None:
            conn.close()

if __name__ == "__main__":
    seed_data()