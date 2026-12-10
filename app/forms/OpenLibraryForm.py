from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField


class OpenLibraryForm(FlaskForm):
    book = StringField("Enter an author")
    submit = SubmitField("Submit")