from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, validators


class PoetryDbForm(FlaskForm):
    poet_1 = StringField("Enter a poet:", validators=[validators.input_required()])
    poet_2 = StringField("Enter a second poet:", validators=[validators.input_required()])
    poet_3 = StringField("Enter a third poet:", validators=[validators.input_required()])
    submit = SubmitField("Submit")