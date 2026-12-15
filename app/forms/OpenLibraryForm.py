from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, validators


class OpenLibraryForm(FlaskForm):
    book = StringField("Enter an author:", validators=[validators.input_required()])
    submit = SubmitField("Submit")