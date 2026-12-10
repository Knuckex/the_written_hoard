from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField


class ItunesForm(FlaskForm):
    film = StringField("Enter a name as a search term")
    submit = SubmitField("Submit")