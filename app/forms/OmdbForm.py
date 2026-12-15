from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, validators


class OmdbForm(FlaskForm):
    film = StringField("Enter a film title search term:", 
                       validators=[validators.input_required()])
    submit = SubmitField("Submit")