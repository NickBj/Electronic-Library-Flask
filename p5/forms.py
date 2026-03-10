from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, PasswordField, FileField, SubmitField, validators

class LoginForm(FlaskForm):
    username = StringField('Username', [
        validators.Length(min=2, max=50),
        validators.DataRequired(message='Username field is required')
    ])
    password = PasswordField('Password', [
        validators.Length(min=8, max=50, message='Password must contain at least 8 characters'),
        validators.DataRequired(message='Password field is required')
    ])

class RegisterForm(FlaskForm):
    username = StringField('Username', [
        validators.Length(min=2, max=50),
        validators.DataRequired(message='Username field is required')
    ])
    password = PasswordField('Password', [
        validators.Length(min=8, max=50, message='Invalid password'),
        validators.DataRequired(message='Password field is required'),
        validators.EqualTo('password_repeat', message='Passwords must match')
    ])
    password_repeat = PasswordField('PasswordRepeat')

class BookForm(FlaskForm):
    title = StringField('Title', [
        validators.Length(min=2, max=50)
    ])
    author = StringField('Author', [
        validators.Length(min=2, max=50)
    ])
    cover = FileField('Cover', validators=[FileAllowed(['jpg', 'png', 'jpeg'], 'Images only!')])
