from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, PyMongoError
import config

def get_mongo_client(connection_string):
    """Встановлює з'єднання з MongoDB."""
    try:
        client = MongoClient(connection_string)
        client.admin.command('ping')
        print("З'єднання з MongoDB успішно встановлено!")
        return client
    except ConnectionFailure as e:
        print(f"Не вдалося підключитися до MongoDB: {e}")
        return None
    except Exception as e:
        print(f"Виникла помилка: {e}")
        return None

def get_collection(client):
    """Отримує доступ до колекції."""
    if client:
        db = client[config.MONGO_DB_NAME]
        return db[config.MONGO_COLLECTION_NAME]
    return None

def create_demo_data(collection):
    """Створення початкових даних."""
    print("\n--- Створення початкових даних ---")
    try:
        collection.delete_many({})
        print("Колекцію очищено.")
        demo_cats = [
            {"name": "barsik", "age": 3, "features": ["ходить в капці", "дає себе гладити", "рудий"]},
            {"name": "murzik", "age": 5, "features": ["любить спати", "їсть рибу", "сірий"]},
            {"name": "pushok", "age": 1, "features": ["дуже активний", "білий", "пухнастий"]}
        ]
        result = collection.insert_many(demo_cats)
        print(f"Додано {len(result.inserted_ids)} котів.")
    except PyMongoError as e:
        print(f"Помилка при створенні даних: {e}")

def read_all_cats(collection):
    """Виводить всі записи з колекції."""
    print("\n--- Всі коти в колекції ---")
    try:
        cats = collection.find({})
        count = 0
        for cat in cats:
            print(cat)
            count += 1
        if count == 0:
            print("Колекція порожня.")
    except PyMongoError as e:
        print(f"Помилка при читанні даних: {e}")

def read_cat_by_name(collection, name):
    """Виводить інформацію про кота за ім'ям."""
    print(f"\n--- Пошук кота за ім'ям '{name}' ---")
    try:
        cat = collection.find_one({"name": name})
        if cat:
            print(cat)
        else:
            print(f"Кота з ім'ям '{name}' не знайдено.")
    except PyMongoError as e:
        print(f"Помилка при пошуку кота: {e}")

def update_cat_age(collection, name, new_age):
    """Оновлює вік кота за ім'ям."""
    print(f"\n--- Оновлення віку кота '{name}' на {new_age} ---")
    try:
        result = collection.update_one({"name": name}, {"$set": {"age": new_age}})
        if result.matched_count > 0:
            print(f"Вік кота '{name}' оновлено. Модифіковано: {result.modified_count}")
        else:
            print(f"Кота з ім'ям '{name}' не знайдено.")
    except PyMongoError as e:
        print(f"Помилка при оновленні віку: {e}")

def add_feature_to_cat(collection, name, new_feature):
    """Додає нову характеристику до списку features."""
    print(f"\n--- Додавання характеристики '{new_feature}' коту '{name}' ---")
    try:
        result = collection.update_one({"name": name}, {"$push": {"features": new_feature}})
        if result.matched_count > 0:
            print(f"Характеристику додано. Модифіковано: {result.modified_count}")
        else:
            print(f"Кота з ім'ям '{name}' не знайдено.")
    except PyMongoError as e:
        print(f"Помилка при доданні характеристики: {e}")

def delete_cat_by_name(collection, name):
    """Видаляє запис з колекції за ім'ям."""
    print(f"\n--- Видалення кота за ім'ям '{name}' ---")
    try:
        result = collection.delete_one({"name": name})
        if result.deleted_count > 0:
            print(f"Кота '{name}' видалено. Видалено: {result.deleted_count}")
        else:
            print(f"Кота з ім'ям '{name}' не знайдено.")
    except PyMongoError as e:
        print(f"Помилка при видаленні кота: {e}")

def delete_all_cats(collection):
    """Видаляє всі записи з колекції."""
    print("\n--- Видалення всіх котів ---")
    try:
        result = collection.delete_many({})
        print(f"Видалено {result.deleted_count} котів з колекції.")
    except PyMongoError as e:
        print(f"Помилка при видаленні всіх котів: {e}")