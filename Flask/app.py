from flask import Flask, render_template, request, redirect, url_for, flash, abort
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'change-this-secret-in-production'
base_dir = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(base_dir, 'blog.db')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + db_path
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    author = db.Column(db.String(100), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Post {self.id} {self.title}>'

@app.route('/')
def index():
    posts = Post.query.order_by(Post.created_at.desc()).all()
    return render_template('blog/index.html', posts=posts)

@app.route('/post/<int:post_id>')
def post_detail(post_id):
    post = Post.query.get_or_404(post_id)
    return render_template('blog/post_detail.html', post=post)

@app.route('/post/new', methods=('GET','POST'))
def post_create():
    if request.method == 'POST':
        title = request.form.get('title','').strip()
        content = request.form.get('content','').strip()
        author = request.form.get('author','').strip()
        if not title or not content:
            flash('Title and content are required.', 'danger')
            return render_template('blog/post_form.html', post=None)
        post = Post(title=title, content=content, author=author)
        db.session.add(post)
        db.session.commit()
        flash('Post creato con successo.', 'success')
        return redirect(url_for('index'))
    return render_template('blog/post_form.html', post=None)

@app.route('/post/<int:post_id>/edit', methods=('GET','POST'))
def post_update(post_id):
    post = Post.query.get_or_404(post_id)
    if request.method == 'POST':
        title = request.form.get('title','').strip()
        content = request.form.get('content','').strip()
        author = request.form.get('author','').strip()
        if not title or not content:
            flash('Title and content are required.', 'danger')
            return render_template('blog/post_form.html', post=post)
        post.title = title
        post.content = content
        post.author = author
        db.session.commit()
        flash('Post aggiornato con successo.', 'success')
        return redirect(url_for('post_detail', post_id=post.id))
    return render_template('blog/post_form.html', post=post)

@app.route('/post/<int:post_id>/delete', methods=('GET','POST'))
def post_delete(post_id):
    post = Post.query.get_or_404
