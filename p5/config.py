import os

class Config:
    SECRET_KEY = '3258e215-267a-48e5-a48f-ff877abeed64'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///library.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.path.join('app', 'static', 'uploads')
    WTF_CSRF_ENABLED = True