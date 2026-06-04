from flask import Flask
from config import Config
from app.models import db
from app.utils import get_sidebar_icon
from flask_wtf.csrf import CSRFProtect

csrf = CSRFProtect()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    csrf.init_app(app)

    app.context_processor(lambda: {'get_sidebar_icon': get_sidebar_icon})

    with app.app_context():
        from app.models import Emotion, Category, Memory, Setting, Icon
        db.create_all()

        if Emotion.query.count() == 0:
            from app.default_icons import get_default_icon
            defaults = [
                ('Happy', '#FFD166'),
                ('Sad', '#6C757D'),
                ('Excited', '#EF476F'),
                ('Grateful', '#06D6A0'),
                ('Nostalgic', '#118AB2'),
                ('Reflective', '#073B4C'),
                ('Anxious', '#9C89B8'),
                ('Peaceful', '#F4A261')
            ]
            for name, color in defaults:
                emotion = Emotion(name=name, color=color)
                emotion.icon_svg = get_default_icon('emotion', name.lower())
                db.session.add(emotion)
            db.session.commit()

        if Category.query.count() == 0:
            from app.default_icons import get_default_icon
            defaults = [
                ('Personal', 'Personal moments'),
                ('Family', 'Family memories'),
                ('Friends', 'Time with friends'),
                ('Achievement', 'Accomplishments'),
                ('Travel', 'Travel experiences')
            ]
            for name, desc in defaults:
                cat = Category(name=name, description=desc)
                cat.icon_svg = get_default_icon('category', name.lower())
                db.session.add(cat)
            db.session.commit()

        if Setting.query.filter_by(key='sidebar_home_icon').first() is None:
            from app.default_icons import get_default_icon
            icons = {
                'sidebar_home_icon': get_default_icon('sidebar', 'home'),
                'sidebar_search_icon': get_default_icon('sidebar', 'search'),
                'sidebar_favorites_icon': get_default_icon('sidebar', 'star'),
                'sidebar_settings_icon': get_default_icon('sidebar', 'settings'),
                'sidebar_trash_icon': get_default_icon('sidebar', 'trash'),
                'sidebar_plus_icon': get_default_icon('sidebar', 'plus'),
            }
            for key, svg in icons.items():
                db.session.add(Setting(key=key, value=svg))
            db.session.commit()

    from app.routes.main import main_bp
    from app.routes.memories import memories_bp
    from app.routes.search import search_bp
    from app.routes.trash import trash_bp
    from app.routes.settings import settings_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(memories_bp)
    app.register_blueprint(search_bp)
    app.register_blueprint(trash_bp)
    app.register_blueprint(settings_bp)

    return app