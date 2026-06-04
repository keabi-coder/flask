from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, date

db = SQLAlchemy()

class Emotion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    color = db.Column(db.String(7), nullable=False, default='#CCCCCC')
    icon_svg = db.Column(db.Text, nullable=True)

    memories = db.relationship('Memory', backref='emotion', lazy='dynamic')

    @staticmethod
    def is_in_use(emotion_id):
        return Memory.query.filter_by(emotion_id=emotion_id, trashed=False).count() > 0

class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.String(200), nullable=True)
    color = db.Column(db.String(7), nullable=True)
    icon_svg = db.Column(db.Text, nullable=True)

    memories = db.relationship('Memory', backref='category', lazy='dynamic')

    @staticmethod
    def is_in_use(category_id):
        return Memory.query.filter_by(category_id=category_id, trashed=False).count() > 0

class Memory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    date = db.Column(db.Date, nullable=False, default=date.today)
    emotion_id = db.Column(db.Integer, db.ForeignKey('emotion.id'), nullable=True)
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'), nullable=True)
    favorite = db.Column(db.Boolean, default=False)
    trashed = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Setting(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    key = db.Column(db.String(100), unique=True, nullable=False)
    value = db.Column(db.Text, nullable=True)

class Icon(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    svg_content = db.Column(db.Text, nullable=False)