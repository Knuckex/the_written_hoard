from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField


class PoetryDbForm(FlaskForm):
    poet_1 = StringField("Enter a poet]")
    poet_2 = StringField("Enter a second poet")
    poet_3 = StringField("Enter a third poet")
    submit = SubmitField("Submit")