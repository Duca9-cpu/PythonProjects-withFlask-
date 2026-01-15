import sqlite3

def init_db():
    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS tasks (
                        id INTEGER PRIMARY KEY AUTOINCREMENT, 
                        task TEXT NOT NULL
                    )""")
    conn.commit()
    conn.close()
                    
def add_task(task):
    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
    conn.commit()
    conn.close()
    print(f"Task added successfully: {task}")

def get_tasks():
    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()
    conn.close()
    return tasks

def delete_task(task_id):
    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    print(f"Task {task_id} deleted.")

init_db()

def menu():
    while True:
        print("\nTask LIST MENU")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            task = input("insert the task: ")
            add_task(task)
        elif choice == '2':
            tasks = get_tasks()
            print("Task list:")
            for task in tasks:
                print(f" > {task[0]}. {task[1]}")
        elif choice == '3':
            task_id = input("Enter the task ID to delete: ")
            if task_id.isdigit():
                delete_task(int(task_id))
        elif choice == '4':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

menu()
