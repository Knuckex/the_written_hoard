import re
import pandas as pd
import json
import base64
import io
import matplotlib.pyplot as plt

from flask import Blueprint, render_template, request, current_app
from datetime import datetime
from flask import render_template
from matplotlib.figure import Figure

from .services.apis.ApiClient import *
from .services.apis.itunes import *
from .services.apis.omdb import *
from .services.apis.open_library import *
from .services.apis.poetrydb import *

from .services.visualisation.omdb import *
from .services.visualisation.open_library import *
from .services.visualisation.poetrydb import *

from .forms.ItunesForm import ItunesForm
from .forms.OmdbForm import OmdbForm
from .forms.OpenLibraryForm import OpenLibraryForm
from .forms.PoetryDbForm import PoetryDbForm

root_bp = Blueprint("root", __name__)


@root_bp.route("/")
def home_page():
    return render_template("home.html")


#region open library
@root_bp.route("/api/open_library")
def create_open_library_api_page():
    api_response = search_authors("Clive Cussler")
    author_name = "Clive Cussler"
    author_pie_chart = create_author_pie_chart(api_response)

    buf = io.BytesIO()
    author_pie_chart.savefig(buf, format="png")
    chart_data = base64.b64encode(buf.getvalue()).decode("ascii")

    return render_template(
        "open_library_api.html",
        response=api_response,
        title=author_name,
        chart=chart_data
        )
#endregion


#region poetryDB
@root_bp.route("/api/poetrydb", methods=["GET", "POST"])
def create_poetrydb_api_page():

    form = PoetryDbForm()
    form_error = ""
    body_text = "Please enter 3 poets. Suggested search: Emily Dickinson, \
            Adam Lindsay Gordon, William Wordsworth. \n\
        For an incorrect search just change a letter, this api is just a \
            simple path e.g. /author/Dickinson/info"
    response_list = list() 
    poem_count_chart = None
    merged_responses = None
    
    try:
        if form.validate_on_submit():
            for field in form:
                #iterating through the form gets all fields not just inputs
                #so filtering out unecessary ones
                if field.type in ("CSRFTokenField", "SubmitField"):
                    continue
                #this will filter out blank fields
                if field.data:
                    api_response = search_poets(field.data)
                    if type(api_response) == str:
                        raise ApiError(api_response)
                    response_list.append(api_response)

            if response_list:
                    merged_responses = append_poet_data(response_list)
                    
                    if merged_responses is not None:
                        poem_count_chart = create_bar_chart(merged_responses)
            
                    if poem_count_chart is not None:
                        buf = io.BytesIO()
                        poem_count_chart.savefig(buf, format="png")
                        plt.close(poem_count_chart)
                        poem_count_chart = base64.b64encode(buf.getvalue()).decode("ascii")        
    except ApiError as e:
            form_error = str(e)


    return render_template(
                "poetrydb_api.html",
                title="Poetry DB API",
                form_error= form_error,
                form=form,
                body = body_text,
                chart = poem_count_chart
            )

#endregion


#region OMDB
@root_bp.route("/api/omdb", methods=["GET", "POST"])
def create_omdb_api_page():

    form = OmdbForm()
    form_error = ""
    body_text = "Suggested search: Batman. \
        For an incorrect search you can try Batmane."
    chart_data = None

    if form.validate_on_submit:
        search_term = form.film.data

        if search_term is not None:
            api_response = create_film_chart_data(search_term)

            if type(api_response) == pd.DataFrame and api_response is not None:
                ratings_bar_chart = create_rating_comparison(api_response)
                buf = io.BytesIO()
                ratings_bar_chart.savefig(buf, format="png")
                plt.close(ratings_bar_chart)
                chart_data = base64.b64encode(buf.getvalue()).decode("ascii")
                body_text = "Results found, showing top 5 by rating"

            elif type(api_response) == str and api_response is not None:
                body_text = f"No results returned for {search_term}, we received \
                    the following message: {api_response}"

            else:
                body_text = "No results returned"
    else:
        form_error = "Not a valid entry"

    return render_template(
        "omdb_api.html",
        title="OMDB API Search",
        form_error=form_error,
        form=form,
        chart=chart_data,
        body=body_text
        )
#endregion


#region Itunes
@root_bp.route("/api/itunes", methods=["GET", "POST"])
def create_itunes_api_page():
    
    form = ItunesForm()
    name = ""
    form_error = ""
    body_text = "Suggested search: Eric Trexler"


    if form.validate_on_submit:
        name = form.name.data

        if name is not None:
            api_response = search_podcasts(name)
            author_name = name

            if api_response is not None:
                total_appearances, unique_podcast_count = find_podcast_appearances(api_response) 
                body_text = f"{author_name}, has appeared on {total_appearances} podcast \
                    episodes across {unique_podcast_count} different podcasts"
                hide_chart = False
            else:
                body_text = f"There have been no appearances by {author_name} on podcasts \
                    according to Apple"
    else:
        form_error = "Not a valid entry"

    
    return render_template(
            "itunes_api.html",
            title="Itunes API Search",
            form=form,
            form_error=form_error,
            body=body_text,
            )
#endregion