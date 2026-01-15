import sqlite3

DB_FILE = 'gestorestudentiunict.db'

def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS studenti (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nome TEXT NOT NULL,
                        cognome TEXT NOT NULL,
                        matricola TEXT NOT NULL,
                        voti TEXT
                    )""")
    conn.commit()
    conn.close()

def add_student(nome, cognome, matricola, voti):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO studenti (nome, cognome, matricola, voti) VALUES (?, ?, ?, ?)",
                   (nome, cognome, matricola, voti))
    conn.commit()
    inserted_id = cursor.lastrowid
    conn.close()
    print(f"Studente aggiunto con ID {inserted_id}: {nome} {cognome} ({matricola})")

def get_students():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM studenti")
    students = cursor.fetchall()
    conn.close()
    return students


def delete_student(student_id):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM studenti WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()
    print(f"Studente con ID {student_id} rimosso dal database.")

def update_student(student_id, field, new_value):
    if field not in ["nome", "cognome", "matricola", "voti"]:
        print("Puoi modificare solo: nome, cognome, matricola o voti.")
        return
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    sql = f"UPDATE studenti SET {field} = ? WHERE id = ?"
    cursor.execute(sql, (new_value, student_id))
    conn.commit()
    conn.close()
    print(f"Studente {student_id} aggiornato con successo.")
    
def media_voti(voti):
    if not voti:
        return 0
    voti_list = [int(v.strip()) for v in voti.split(',')]
    return sum(voti_list) / len(voti_list)

def menu():
    init_db()
    while True:
        print("\nGESTORE STUDENTI UNICT")
        print("1. Aggiungi Studente")
        print("2. Visualizza Studenti")
        print("3. Aggiorna Studente")
        print("4. Elimina Studente")
        print("5. Esci")

        choice = input("Inserisci la tua scelta: ")

        if choice == '1':
            nome = input("Nome: ")
            cognome = input("Cognome: ")
            matricola = input("Matricola: ")
            voti = input("Inserisci voti separati da virgola (es. 28,30,27): ")
            add_student(nome, cognome, matricola, voti)

        elif choice == '2':
            studenti = get_students()
            print("\nElenco studenti:")
            for s in studenti:
                voti_list = [int(v.strip()) for v in s[4].split(',')] if s[4] else []
                media = sum(voti_list)/len(voti_list) if voti_list else 0
                print(f" > ID: {s[0]} | {s[1]} {s[2]} | Matricola: {s[3]} | Voti: {s[4] or 'Nessun voto'} | Media: {media:.2f}")

        elif choice == '3':
            student_id = input("Inserisci l'ID dello studente da aggiornare: ")
            if student_id.isdigit():
                field = input("Quale campo vuoi modificare (nome/cognome/matricola/voti)? ")
                new_value = input(f"Inserisci il nuovo valore per {field}: ")
                update_student(int(student_id), field, new_value)

        elif choice == '4':
            student_id = input("Inserisci l'ID dello studente da eliminare: ")
            if student_id.isdigit():
                delete_student(int(student_id))

        elif choice == '5':
            print("Uscita dal programma...")
            break

        else:
            print("Scelta non valida. Riprova.")
menu()
