from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db, csrf
from app.models import Memory

trash_bp = Blueprint('trash', __name__)

@trash_bp.route('/trash')
def trash_view():
    memories = Memory.query.filter_by(trashed=True).order_by(Memory.updated_at.desc()).all()
    return render_template('trash.html', memories=memories)

@csrf.exempt
@trash_bp.route('/memory/<int:id>/restore', methods=['POST'])
def restore_memory(id):
    memory = Memory.query.get_or_404(id)
    memory.trashed = False
    db.session.commit()
    flash('Memory restored.', 'success')
    return redirect(url_for('trash.trash_view'))

@csrf.exempt
@trash_bp.route('/memory/<int:id>/delete-permanent', methods=['POST'])
def delete_permanent(id):
    memory = Memory.query.get_or_404(id)
    db.session.delete(memory)
    db.session.commit()
    flash('Memory permanently deleted.', 'danger')
    return redirect(url_for('trash.trash_view'))