from flask import Blueprint, render_template, request
from app import db
from app.models import Memory, Emotion, Category
from sqlalchemy import or_

search_bp = Blueprint('search', __name__)

@search_bp.route('/search')
def search():
    query_str = request.args.get('q', '').strip()
    sort = request.args.get('sort', 'newest')
    filter_year = request.args.get('year', type=int)
    filter_emotion = request.args.get('emotion', type=int)
    filter_category = request.args.get('category', type=int)
    filter_start_date = request.args.get('start_date')
    filter_end_date = request.args.get('end_date')
    favorites_only = request.args.get('favorites') == '1'

    memories_query = Memory.query.filter_by(trashed=False)

    if query_str:
        search_term = f'%{query_str}%'
        memories_query = memories_query.filter(
            or_(
                Memory.title.ilike(search_term),
                Memory.description.ilike(search_term)
            )
        )

    if filter_year:
        memories_query = memories_query.filter(db.extract('year', Memory.date) == filter_year)
    if filter_emotion:
        memories_query = memories_query.filter(Memory.emotion_id == filter_emotion)
    if filter_category:
        memories_query = memories_query.filter(Memory.category_id == filter_category)
    if filter_start_date:
        memories_query = memories_query.filter(Memory.date >= filter_start_date)
    if filter_end_date:
        memories_query = memories_query.filter(Memory.date <= filter_end_date)
    if favorites_only:
        memories_query = memories_query.filter(Memory.favorite == True)

    if sort == 'oldest':
        memories_query = memories_query.order_by(Memory.date.asc())
    elif sort == 'alphabetical':
        memories_query = memories_query.order_by(Memory.title.asc())
    elif sort == 'favorites':
        memories_query = memories_query.order_by(Memory.favorite.desc(), Memory.date.desc())
    elif sort == 'recent_edit':
        memories_query = memories_query.order_by(Memory.updated_at.desc())
    else:
        memories_query = memories_query.order_by(Memory.date.desc())

    memories = memories_query.all()

    years = db.session.query(db.extract('year', Memory.date))\
        .filter(Memory.trashed == False)\
        .distinct()\
        .order_by(db.extract('year', Memory.date).desc())\
        .all()
    years = [int(y[0]) for y in years if y[0] is not None]

    emotions = Emotion.query.all()
    categories = Category.query.all()

    return render_template('search.html',
                           memories=memories,
                           query_str=query_str,
                           sort=sort,
                           years=years,
                           emotions=emotions,
                           categories=categories,
                           filter_year=filter_year,
                           filter_emotion=filter_emotion,
                           filter_category=filter_category,
                           filter_start_date=filter_start_date,
                           filter_end_date=filter_end_date,
                           favorites_only=favorites_only)