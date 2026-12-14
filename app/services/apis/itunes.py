from flask import current_app
import pandas as pd

def search_podcasts(search_term: str) -> pd.DataFrame | None:
    """input a search term, search episode titles and return data frame"""

    #Specifying the a podcastEpisode search gives the results 
    # most in line with expectations.
    api = current_app.extensions["itunes_api"]
    data = api.get_json(
        current_app.config["ITUNES_SEARCH"],
        {
         "term": search_term,
         "media": "podcasts",
         "entity": "podcastEpisode"
        }
    )

    result_count = int(data["resultCount"])
    print(result_count)
    if result_count == 0:
        return None
    
    results = pd.json_normalize(data["results"])
    results = results[["collectionName", "trackName", "trackViewUrl"]]
    
    return results


def find_podcast_appearances(api_response: pd.DataFrame) -> tuple[int, int]:
    """filter dataframe to get total count and a count of unique collection names"""

    #find the total number of podcast episodes they appeared on
    total_rows = len(api_response.index)

    #find the number of different podcasts they appeared on
    unique_podcasts_df = api_response.drop_duplicates(subset=["collectionName"])
    unique_podcasts_count = len(unique_podcasts_df.index)


    return total_rows, unique_podcasts_count