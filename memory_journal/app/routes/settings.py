from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Emotion, Category, Setting
from app.utils import sanitize_svg

settings_bp = Blueprint('settings', __name__)

@settings_bp.route('/settings')
def settings_view():
    emotions = Emotion.query.all()
    categories = Category.query.all()
    return render_template('settings.html', emotions=emotions, categories=categories)

@settings_bp.route('/emotion/add', methods=['POST'])
def add_emotion():
    name = request.form.get('name', '').strip()
    color = request.form.get('color', '#CCCCCC')
    icon_svg = sanitize_svg(request.form.get('icon_svg', ''))
    if not name:
        flash('Emotion name is required.', 'danger')
        return redirect(url_for('settings.settings_view'))
    if Emotion.query.filter_by(name=name).first():
        flash('Emotion already exists.', 'danger')
        return redirect(url_for('settings.settings_view'))
    emotion = Emotion(name=name, color=color, icon_svg=icon_svg if icon_svg else None)
    db.session.add(emotion)
    db.session.commit()
    flash('Emotion added.', 'success')
    return redirect(url_for('settings.settings_view'))

@settings_bp.route('/emotion/<int:id>/edit', methods=['POST'])
def edit_emotion(id):
    emotion = Emotion.query.get_or_404(id)
    name = request.form.get('name', '').strip()
    color = request.form.get('color', emotion.color)
    icon_svg = sanitize_svg(request.form.get('icon_svg', ''))
    if not name:
        flash('Emotion name is required.', 'danger')
        return redirect(url_for('settings.settings_view'))
    existing = Emotion.query.filter(Emotion.name == name, Emotion.id != id).first()
    if existing:
        flash('Another emotion with that name already exists.', 'danger')
        return redirect(url_for('settings.settings_view'))
    emotion.name = name
    emotion.color = color
    if icon_svg:
        emotion.icon_svg = icon_svg
    db.session.commit()
    flash('Emotion updated.', 'success')
    return redirect(url_for('settings.settings_view'))

@settings_bp.route('/emotion/<int:id>/delete', methods=['POST'])
def delete_emotion(id):
    if Emotion.is_in_use(id):
        flash('Cannot delete emotion because memories still use it.', 'danger')
    else:
        emotion = Emotion.query.get_or_404(id)
        db.session.delete(emotion)
        db.session.commit()
        flash('Emotion deleted.', 'info')
    return redirect(url_for('settings.settings_view'))

@settings_bp.route('/category/add', methods=['POST'])
def add_category():
    name = request.form.get('name', '').strip()
    description = request.form.get('description', '').strip()
    color = request.form.get('color', None)
    icon_svg = sanitize_svg(request.form.get('icon_svg', ''))
    if not name:
        flash('Category name is required.', 'danger')
        return redirect(url_for('settings.settings_view'))
    if Category.query.filter_by(name=name).first():
        flash('Category already exists.', 'danger')
        return redirect(url_for('settings.settings_view'))
    category = Category(
        name=name,
        description=description if description else None,
        color=color if color else None,
        icon_svg=icon_svg if icon_svg else None
    )
    db.session.add(category)
    db.session.commit()
    flash('Category added.', 'success')
    return redirect(url_for('settings.settings_view'))

@settings_bp.route('/category/<int:id>/edit', methods=['POST'])
def edit_category(id):
    category = Category.query.get_or_404(id)
    name = request.form.get('name', '').strip()
    description = request.form.get('description', '').strip()
    color = request.form.get('color', None)
    icon_svg = sanitize_svg(request.form.get('icon_svg', ''))
    if not name:
        flash('Category name is required.', 'danger')
        return redirect(url_for('settings.settings_view'))
    existing = Category.query.filter(Category.name == name, Category.id != id).first()
    if existing:
        flash('Another category with that name already exists.', 'danger')
        return redirect(url_for('settings.settings_view'))
    category.name = name
    category.description = description if description else None
    category.color = color if color else None
    if icon_svg:
        category.icon_svg = icon_svg
    db.session.commit()
    flash('Category updated.', 'success')
    return redirect(url_for('settings.settings_view'))

@settings_bp.route('/category/<int:id>/delete', methods=['POST'])
def delete_category(id):
    if Category.is_in_use(id):
        flash('Cannot delete category because memories still use it.', 'danger')
    else:
        category = Category.query.get_or_404(id)
        db.session.delete(category)
        db.session.commit()
        flash('Category deleted.', 'info')
    return redirect(url_for('settings.settings_view'))

@settings_bp.route('/sidebar-icon/update', methods=['POST'])
def update_sidebar_icon():
    key = request.form.get('key')
    svg = sanitize_svg(request.form.get('svg', ''))
    if not key or not svg:
        flash('Invalid data.', 'danger')
        return redirect(url_for('settings.settings_view'))
    setting = Setting.query.filter_by(key=key).first()
    if setting:
        setting.value = svg
    else:
        db.session.add(Setting(key=key, value=svg))
    db.session.commit()
    flash('Sidebar icon updated.', 'success')
    return redirect(url_for('settings.settings_view'))