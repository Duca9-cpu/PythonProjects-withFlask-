from flask import Flask, request  # pyright: ignore[reportMissingImports]
from flask_sqlalchemy import SQLAlchemy  # pyright: ignore[reportMissingImports]



app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog_con.db'

db = SQLAlchemy(app)

# definizione del modello
class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)

#creazione del database e delle tabelle
with app.app_context():
    db.create_all()

app.route('/create', methods=['POST'])
def create_post():
    new_post = Post(title=title, content=content)
    title = request.form['title']  
    content = request.form['content'] 

    new_post = Post(title=title, content=content)

    db.session.add(new_post)
    db.session.commit()
    return 'Post created'

if __name__ == '__main__':
    app.run(debug=True) 
