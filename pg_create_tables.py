import psycopg2
from psycopg2 import sql
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import config

def create_db_and_tables():
    conn = None
    try:
        conn = psycopg2.connect(
            dbname="postgres",
            user=config.PG_USER,
            password=config.PG_PASS,
            host=config.PG_HOST,
            port=config.PG_PORT
        )
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cur = conn.cursor()

        db_name = config.PG_DBNAME
        
        cur.execute(f"SELECT 1 FROM pg_database WHERE datname = %s", (db_name,))
        exists = cur.fetchone()
        
        if not exists:
            cur.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(db_name)))
            print(f"Базу даних '{db_name}' створено.")
        else:
            print(f"База даних '{db_name}' вже існує.")
            
        cur.close()
        conn.close()

        conn = psycopg2.connect(
            dbname=db_name,
            user=config.PG_USER,
            password=config.PG_PASS,
            host=config.PG_HOST,
            port=config.PG_PORT
        )
        cur = conn.cursor()

        cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            fullname VARCHAR(100) NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL
        );
        """)
        cur.execute("""
        CREATE TABLE IF NOT EXISTS status (
            id SERIAL PRIMARY KEY,
            name VARCHAR(50) UNIQUE NOT NULL
        );
        """)
        cur.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id SERIAL PRIMARY KEY,
            title VARCHAR(100) NOT NULL,
            description TEXT,
            status_id INTEGER,
            user_id INTEGER,
            FOREIGN KEY (status_id) REFERENCES status(id),
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );
        """)

        statuses = [('new',), ('in progress',), ('completed',)]
        cur.executemany("INSERT INTO status (name) VALUES (%s) ON CONFLICT (name) DO NOTHING;", statuses)
        conn.commit()
        print("Таблиці 'users', 'status' та 'tasks' успішно створено та ініціалізовано статусами.")

    except (Exception, psycopg2.DatabaseError) as error:
        print(f"Помилка під час роботи з PostgreSQL: {error}")
    finally:
        if conn is not None:
            cur.close()
            conn.close()

if __name__ == '__main__':
    create_db_and_tables()