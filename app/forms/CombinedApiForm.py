from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, validators


class CombinedApiForm(FlaskForm):
    name = StringField("Enter a name as a search term:", validators=[validators.input_required()])
    submit = SubmitField("Submit")