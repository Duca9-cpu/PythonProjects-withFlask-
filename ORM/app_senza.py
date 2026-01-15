import sqlite3
from flask import Flask, request   # pyright: ignore[reportMissingImports]

app = Flask(__name__)

# connessione al database
def get_db_connection():
    conn = sqlite3.connect('blog_senza.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS posts (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        title TEXT NOT NULL,
                        content TEXT NOT NULL
                      )''')
    return conn


def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS posts (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        title TEXT NOT NULL,
                        content TEXT NOT NULL
                      )''')
    conn.commit()
    conn.close()


# route per creare un post
@app.route('/posts', methods=['POST'])
def create_post():
    title = request.form['title']
    content = request.form['content']

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO posts (title, content) VALUES (?, ?)', (title, content))
    conn.commit()
    conn.close()
    return 'Post created'


if __name__ == '__main__':
    init_db()
    app.run(debug=True)
