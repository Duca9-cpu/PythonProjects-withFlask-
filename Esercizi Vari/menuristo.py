import sqlite3

DB_FILE = 'menu.db'

def init_db():
    conn = sqlite3.connect('menu.db')
    cursor = conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS menu (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        price REAL NOT NULL,
                        ingredients TEXT
                    )""")
    conn.commit()
    conn.close()

def add_dish(name, price, ingredients):
    conn = sqlite3.connect('menu.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO menu (name, price, ingredients) VALUES (?, ?, ?)",
                   (name, price, ingredients))
    conn.commit()
    inserted_id = cursor.lastrowid
    conn.close()
    print(f"Dish added with ID {inserted_id}: {name} - {price}€")

def get_dishes():
    conn = sqlite3.connect('menu.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM menu")
    dishes = cursor.fetchall()
    conn.close()
    return dishes

def delete_dish(dish_id):
    conn = sqlite3.connect('menu.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM menu WHERE id = ?", (dish_id,))
    conn.commit()
    conn.close()
    print(f"Dish {dish_id} removed from menu.")

def update_dish(dish_id, field, new_value):
    if field not in ["name", "price", "ingredients"]:
        print("You can only update name, price or ingredients.")
        return
    conn = sqlite3.connect('menu.db')
    cursor = conn.cursor()
    sql = f"UPDATE menu SET {field} = ? WHERE id = ?"
    cursor.execute(sql, (new_value, dish_id))
    conn.commit()
    conn.close()
    print(f"Dish {dish_id} updated successfully.")

def menu():
    init_db()
    while True:
        print("\nMENU SUPERVISION")
        print("1. Add Dish")
        print("2. View Dishes")
        print("3. Update Dish")
        print("4. Delete Dish")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Enter dish name: ")
            price = input("Enter dish price: ")
            ingredients = input("Enter dish ingredients: ")
            add_dish(name, price, ingredients)

        elif choice == '2':
            dishes = get_dishes()
            print("Menu:")
            for dish in dishes:
                print(f" > {dish[0]}. {dish[1]} - {dish[2]}€ (Ingredients: {dish[3]})")

        elif choice == '3':
            dish_id = input("Enter the dish ID to update: ")
            if dish_id.isdigit():
                field = input("Which field do you want to update (name/price/ingredients)? ")
                new_value = input(f"Enter new value for {field}: ")
                update_dish(int(dish_id), field, new_value)

        elif choice == '4':
            dish_id = input("Enter the dish ID to delete: ")
            if dish_id.isdigit():
                delete_dish(int(dish_id))

        elif choice == '5':
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

menu()
