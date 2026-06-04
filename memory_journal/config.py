import os

basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-keep-it-safe')
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'memory_journal.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    WTF_CSRF_ENABLED = True