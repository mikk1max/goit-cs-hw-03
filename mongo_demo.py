import config
import mongo_crud

def run_mongo_demo():
    """Запускає повний цикл демонстрації CRUD операцій MongoDB."""
    
    client = mongo_crud.get_mongo_client(config.MONGO_CONNECTION_STRING)
    
    if client:
        try:
            collection = mongo_crud.get_collection(client)
            
            if collection is not None:                
                mongo_crud.create_demo_data(collection)
                
                mongo_crud.read_all_cats(collection)
                mongo_crud.read_cat_by_name(collection, "barsik")
                
                mongo_crud.update_cat_age(collection, "barsik", 4)
                mongo_crud.add_feature_to_cat(collection, "murzik", "любить гратися з м'ячем")
                
                print("\n--- Дані після оновлення ---")
                mongo_crud.read_cat_by_name(collection, "barsik")
                mongo_crud.read_cat_by_name(collection, "murzik")

                mongo_crud.delete_cat_by_name(collection, "pushok")
                
                print("\n--- Дані після видалення 'pushok' ---")
                mongo_crud.read_all_cats(collection)

                mongo_crud.delete_all_cats(collection)
                
                mongo_crud.read_all_cats(collection)

        except Exception as e:
            print(f"Сталася неочікувана помилка: {e}")
        finally:
            client.close()
            print("\nЗ'єднання з MongoDB закрито.")

if __name__ == "__main__":
    run_mongo_demo()