import re
import pandas as pd
import json
import base64
import io

from flask import Blueprint, render_template, request, current_app
from datetime import datetime
from flask import render_template
from matplotlib.figure import Figure

from .services.apis.ApiClient import *

from .services.apis.helpers.open_library import *
from .services.visualisation.open_library import *

from .services.apis.helpers.poetrydb import *
from .services.visualisation.poetrydb import *

from .services.apis.helpers.omdb import *
from .services.visualisation.omdb import *

from .services.apis.helpers.itunes import *

root_bp = Blueprint("root", __name__)

@root_bp.route("/")
def home_page():
    return render_template("home.html")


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

@root_bp.route("/api/poetrydb")
def create_poetrydb_api_page():

    response_list = None
    poem_count_chart = None
    
    try:
        api_response_1 = search_poets("Emily Dickinson")
        api_response_2 = search_poets("Adam Lindsay Gordon")
        api_response_3 = search_poets("William Wordsworth")
        response_list = [api_response_1, api_response_2, api_response_3]

    except ApiError as e:
        print(e)

    if response_list is not None:
        merged_responses = append_poet_data(response_list)
        if merged_responses is not None:
            poem_count_chart = create_bar_chart(merged_responses)

        if poem_count_chart is not None:
            buf = io.BytesIO()
            poem_count_chart.savefig(buf, format="png")
            poem_count_chart = base64.b64encode(buf.getvalue()).decode("ascii")

        return render_template(
            "poetrydb_api.html",
            response=merged_responses,
            title="Open Library",
            chart = poem_count_chart
        )
    else:
        return render_template(
            "poetrydb_api.html"
            )


@root_bp.route("/api/omdb")
def create_omdb_api_page():
    api_response = create_film_chart_data("Batman")
    author_name = "Batman Films"
    ratings_bar_chart = create_rating_comparison(api_response)

    buf = io.BytesIO()
    ratings_bar_chart.savefig(buf, format="png")
    chart_data = base64.b64encode(buf.getvalue()).decode("ascii")

    return render_template(
        "open_library_api.html",
        response=api_response,
        title=author_name,
        chart=chart_data
        )


@root_bp.route("/api/itunes")
def create_itunes_api_page():
    api_response = search_podcasts("Eric Trexler")
    author_name = "Trex"

    if api_response is not None:
        total_appearances, unique_podcast_count = find_podcast_appearances(api_response) 
        body_text = f"{author_name}, has appeared on {total_appearances} podcast \
            episodes across {unique_podcast_count} different podcasts"

    else:
        body_text = f"There have been no appearances by {author_name} on podcasts \
            according to Apple"
    #ratings_bar_chart = create_rating_comparison(api_response)

    # buf = io.BytesIO()
    # ratings_bar_chart.savefig(buf, format="png")
    # chart_data = base64.b64encode(buf.getvalue()).decode("ascii")

    return render_template(
        "open_library_api.html",
        response=api_response,
        title=author_name,
        body=body_text
        )