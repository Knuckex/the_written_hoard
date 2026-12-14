from flask import current_app
import pandas as pd
from .ApiClient import ApiError


def search_films(film: str) -> pd.DataFrame | str:
    """input search term, return data frame of film/tv show list, or None"""

    error_message = ""
    try:    
        api = current_app.extensions["omdb_api"]
        data = api.get_json(None,
            {
            "s": film,
            "apikey": current_app.config["OMDB_API_KEY"]
            }
        )

        # if nothing matches the search, this api will return a 200 code with an 
        # error message in the json. so I'm checking for it and returning the 
        # message to display on the frontend 
        if "Error" in data:
                error_message = data["Error"]
                raise ApiError(error_message)

        film_results = data["Search"]
        film_results = pd.DataFrame(film_results)

        film_details = film_results[["Title", "Year", "imdbID"]]

        return film_details
    
    except ApiError:
        print(error_message)
        return error_message


def get_films(films_df: pd.DataFrame) -> pd.DataFrame:
    """input dataframe of films. get detailed info of each film. return dataframe"""

    api = current_app.extensions["omdb_api"]

    film_ids = films_df["imdbID"]
    complete_film_list = []

    for imdb_id in film_ids:
        data = api.get_json(None,
            {
            "i": imdb_id,
            "apikey": current_app.config["OMDB_API_KEY"]
            }
        )
        results = pd.json_normalize(data)

        #runtime is always in the format of e.g. 150 min.
        results["Runtime"] = results["Runtime"].str.replace(" min", "",  
                                                            regex=True)
    
        complete_film_list.append(results)

    complete_film_df = pd.concat(complete_film_list)
    complete_film_df = complete_film_df.sort_values(by=["imdbRating"], 
                                                    ascending=True)

    return complete_film_df


def create_film_chart_data(film: str) -> pd.DataFrame | str:
    """input search term. orchestrate omdb api calls. return dataframe or None"""

    films = search_films(film)

    if type(films) == pd.DataFrame:
        films_df = get_films(films)
        return films_df
    else:
        return films
