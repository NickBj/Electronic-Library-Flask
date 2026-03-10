from base64 import b64encode
from flask import Blueprint, current_app, render_template, redirect, url_for, request, flash, session
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.utils import secure_filename
from models import db, User, Book
from forms import LoginForm, RegisterForm, BookForm
import os

main = Blueprint('main', __name__)

@main.before_request
def track_history():
    if 'history' not in session:
        session['history'] = []

    if request.path not in session['history']:
        session['history'].append(request.path)

        if len(session['history']) > 10:
            session['history'].pop(0)

@main.route('/history')
def history():
    return render_template('history.html', history=session.get('history', []))

@main.route('/')
@main.route('/index')
def index():
    books = Book.query.all()

    for book in books:
        if book.cover:
            book.cover_base64 = b64encode(book.cover).decode('utf-8')
        else:
            book.cover_base64 = None

    return render_template('index.html', books=books)

@main.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm(request.form)
    if request.method == 'POST' and form.validate():
        username = form.username.data
        password = form.password.data
        user = User.query.filter_by(username=username).first()

        if user:
            flash('Користувач з таким ім\'ям вже зареєстрований!', 'danger')
        else:
            try:
                new_user = User(username=username, password=password)
                db.session.add(new_user)
                db.session.commit()
                flash('Реєстрація пройшла успішно!', 'success')
                return redirect('/register')
            except:
                return 'Отакої! Сталася помилка!'

    return render_template('register.html', form=form)

@main.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect('/')

    form = LoginForm()
    if form.validate_on_submit():
        username = form.username.data
        password = form.password.data
        user = User.query.filter_by(username=username).first()

        if user and user.password == password:
            login_user(user)
            flash('Ви успішно ввійшли!', 'success')
            return redirect('/')
        else:
            flash('Невірний логін або пароль!', 'danger')

    return render_template('login.html', form=form)

@main.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Ви вийшли з акаунту!', 'info')
    return redirect('/')

@main.route('/book/add', methods=['GET', 'POST'])
@login_required
def add_book():
    form = BookForm()
    if form.validate_on_submit():
        file = form.cover.data
        cover_data = None

        if file:
            try:
                cover_data = file.read()
            except Exception as e:
                flash(f'Помилка читання файлу: {e}', 'danger')
                return redirect(request.url)

        try:
            new_book = Book(
                title=form.title.data,
                author=form.author.data,
                cover=cover_data,
                user_id=current_user.id
            )
            db.session.add(new_book)
            db.session.commit()
            flash('Книгу успішно додано!', 'success')
            return redirect('/')
        except Exception as e:
            db.session.rollback()
            flash(f'Помилка додавання книги: {e}', 'danger')

    return render_template('add_book.html', form=form)

@main.route('/book/update/<int:id>', methods=['GET', 'POST'])
@login_required
def update_book(id):
    form = BookForm()
    book_to_update = Book.query.get(id)

    if form.validate_on_submit():
        file = form.cover.data
        cover_data = None

        if file and book_to_update:
            try:
                cover_data = file.read()
            except Exception as e:
                flash(f'Помилка читання файлу: {e}', 'danger')
                return redirect(request.url)

        try:
            book_to_update = Book.query.get(id)
            
            if book_to_update:
                book_to_update.title = form.title.data
                book_to_update.author = form.author.data
                book_to_update.cover = cover_data
                
            db.session.commit()
            flash('Книгу успішно оновлено!', 'success')
            return redirect('/')
        except Exception as e:
            db.session.rollback()
            flash(f'Помилка оновлення книги: {e}', 'danger')

    return render_template('update_book.html', form=form, book=book_to_update)

@main.route('/book/delete/<int:id>', methods=['GET'])
@login_required
def delete_book(id):
    book_to_delete = Book.query.get_or_404(id)
    try:
        db.session.delete(book_to_delete)
        db.session.commit()
        flash('Книгу успішно видалено!', 'success')
    except Exception as e:
        flash(f'Помилка видалення книги: {e}', 'danger')

    return redirect('/')