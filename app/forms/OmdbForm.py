from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField


class OmdbForm(FlaskForm):
    film = StringField("Enter a film title search term")
    submit = SubmitField("Submit")