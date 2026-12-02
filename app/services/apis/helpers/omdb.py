from flask import current_app
import pandas as pd

def search_films(film: str) -> pd.DataFrame:
    api = current_app.extensions["omdb_api"]
    data = api.get_json(None,
        {
         "s": film,
         "apikey": current_app.config["OMDB_API_KEY"]
        }
    )
    
    film_results = data["Search"]
    film_results = pd.DataFrame(film_results)

    film_details = film_results[["Title", "Year", "imdbID"]]

    return film_details


def get_films(films_df: pd.DataFrame) -> pd.DataFrame:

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
        results["Runtime"] = results["Runtime"].str.replace(" min", "",  
                                                            regex=True)
    
        complete_film_list.append(results)

    complete_film_df = pd.concat(complete_film_list)
    complete_film_df = complete_film_df.sort_values(by=["imdbRating"], 
                                                    ascending=True)

    return complete_film_df


def create_film_chart_data(film: str) -> pd.DataFrame:

    films = search_films(film)
    films_df = get_films(films)

    return films_df
