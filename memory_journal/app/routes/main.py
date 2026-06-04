from flask import Blueprint, render_template
from app.models import Memory, Emotion, Category

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    total = Memory.query.filter_by(trashed=False).count()
    favorites = Memory.query.filter_by(favorite=True, trashed=False).count()
    recent = Memory.query.filter_by(trashed=False).order_by(Memory.created_at.desc()).limit(5).all()
    emotion_count = Emotion.query.count()
    category_count = Category.query.count()
    return render_template('index.html',
                           total=total,
                           favorites=favorites,
                           recent=recent,
                           emotion_count=emotion_count,
                           category_count=category_count)