from flask_wtf import FlaskForm
from wtforms import StringField, DateField, SelectField, TextAreaField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length, Optional

class MemoryForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired(), Length(max=200)])
    date = DateField('Date', validators=[DataRequired()])
    description = TextAreaField('Description', validators=[Optional(), Length(max=5000)])
    emotion_id = SelectField('Emotion', coerce=int, validators=[Optional()])
    category_id = SelectField('Category', coerce=int, validators=[Optional()])
    favorite = BooleanField('⭐ Favorite')
    submit = SubmitField('Save Memory')

    def set_choices(self, emotions, categories):
        self.emotion_id.choices = [(0, '-- None --')] + [(e.id, e.name) for e in emotions]
        self.category_id.choices = [(0, '-- None --')] + [(c.id, c.name) for c in categories]