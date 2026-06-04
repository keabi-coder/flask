import re
from flask import request

def sanitize_svg(svg_string):
    if not svg_string:
        return None
    svg_string = re.sub(r'<script[^>]*>.*?</script>', '', svg_string, flags=re.DOTALL | re.IGNORECASE)
    svg_string = re.sub(r'\s(on\w+)\s*=\s*["\'][^"\']*["\']', '', svg_string, flags=re.IGNORECASE)
    return svg_string

def get_sidebar_icon(key):
    from app.models import Setting
    from app.default_icons import get_default_icon
    setting = Setting.query.filter_by(key=key).first()
    if setting and setting.value:
        return setting.value
    if key.startswith('sidebar_') and key.endswith('_icon'):
        icon_name = key[len('sidebar_'):-len('_icon')]
        return get_default_icon('sidebar', icon_name)
    return get_default_icon('default', 'circle')