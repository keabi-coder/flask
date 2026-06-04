from flask import Blueprint, render_template, redirect, url_for, request, flash
from app import db, csrf
from app.models import Memory, Emotion, Category
from app.forms import MemoryForm

memories_bp = Blueprint('memories', __name__)

@memories_bp.route('/memory/<int:id>')
def memory_detail(id):
    memory = Memory.query.get_or_404(id)
    return render_template('memory_detail.html', memory=memory)

@memories_bp.route('/memory/add', methods=['GET', 'POST'])
def add_memory():
    form = MemoryForm()
    emotions = Emotion.query.all()
    categories = Category.query.all()
    form.set_choices(emotions, categories)

    if form.validate_on_submit():
        memory = Memory(
            title=form.title.data,
            date=form.date.data,
            description=form.description.data,
            emotion_id=form.emotion_id.data if form.emotion_id.data != 0 else None,
            category_id=form.category_id.data if form.category_id.data != 0 else None,
            favorite=form.favorite.data
        )
        db.session.add(memory)
        db.session.commit()
        flash('Memory created!', 'success')
        return redirect(url_for('main.index'))
    return render_template('memory_form.html', form=form, action='Add')

@memories_bp.route('/memory/<int:id>/edit', methods=['GET', 'POST'])
def edit_memory(id):
    memory = Memory.query.get_or_404(id)
    form = MemoryForm(obj=memory)
    emotions = Emotion.query.all()
    categories = Category.query.all()
    form.set_choices(emotions, categories)

    if request.method == 'GET':
        form.emotion_id.data = memory.emotion_id if memory.emotion_id else 0
        form.category_id.data = memory.category_id if memory.category_id else 0

    if form.validate_on_submit():
        form.populate_obj(memory)
        db.session.commit()
        flash('Memory updated!', 'success')
        return redirect(url_for('memories.memory_detail', id=memory.id))
    return render_template('memory_form.html', form=form, action='Edit', memory=memory)

@csrf.exempt
@memories_bp.route('/memory/<int:id>/toggle-favorite', methods=['POST'])
def toggle_favorite(id):
    memory = Memory.query.get_or_404(id)
    memory.favorite = not memory.favorite
    db.session.commit()
    return redirect(request.referrer or url_for('main.index'))

@csrf.exempt
@memories_bp.route('/memory/<int:id>/trash', methods=['POST'])
def trash_memory(id):
    memory = Memory.query.get_or_404(id)
    memory.trashed = True
    db.session.commit()
    flash('Memory moved to Trash.', 'info')
    return redirect(request.referrer or url_for('main.index'))