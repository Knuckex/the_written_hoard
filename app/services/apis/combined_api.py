import pandas as pd
from .ApiClient import ApiError
from .poetrydb import search_poets
from .open_library import search_authors
from .itunes import search_podcasts, find_podcast_appearances

def orchestrate_api_calls(search_term: str) -> tuple[pd.DataFrame, str]:
    """call apis/data parsing functions. output a dataframe of combined data"""

    missing_results = ""
    poem_count = 0
    book_count = 0
    output_dataframe = pd.DataFrame()

    try:
        #the omdb api unfortunately only searches by film title, so leaving it out here.
        poetrydb_response = call_poetrydb_api(search_term)

        #just learned about the isinstance function :)
        if isinstance(poetrydb_response, str):
            poem_count = 0
            missing_results += f"No poems found.\n"
        if isinstance(poetrydb_response, pd.DataFrame):
            poem_count = poetrydb_response.iloc[0]
            poem_count = int(poem_count["poem_count"])
            if poem_count == 0:
                missing_results += f"No poems found.\n" 

        open_library_response = call_open_library_api(search_term)

        if isinstance(open_library_response, str):
            book_count = 0
            missing_results += f"No books found.\n"
        if isinstance(open_library_response, pd.DataFrame):
            book_count = open_library_response.iloc[0]
            book_count = int(book_count["work_count"])
            if book_count == 0:
                missing_results += f"No books found.\n"

        total_podcasts, unique_podcasts = call_itunes_api(search_term)

        if total_podcasts == 0:
            missing_results += f"No podcasts found."        

        combined_data = {
            "Poems": pd.Series([poem_count]),
            "Books": pd.Series([book_count]),
            "Total Podcasts": pd.Series([total_podcasts]),
            "Podcast Series": pd.Series([unique_podcasts])
        }
        output_dataframe = pd.DataFrame(combined_data)
    
    except Exception as e:
        print(str(e))

    return output_dataframe, missing_results


def call_poetrydb_api(search_term: str) -> pd.DataFrame | str:

    try:
        poetrydb_data = search_poets(search_term)

        if type(poetrydb_data) == str:
            return poetrydb_data
        
        elif poetrydb_data is not None and type(poetrydb_data) == pd.DataFrame:
            poetrydb_response = poetrydb_data[["name", "poem_count"]]
            return poetrydb_response

        return "poetrydb_api has no data"
    
    except Exception as e:
        print(str(e))
        return str(e)


def call_open_library_api(search_term: str) -> pd.DataFrame | str:

    try:
        open_library_data = search_authors(search_term)
        if open_library_data is not None and type(open_library_data) == str:
            return open_library_data
        
        elif open_library_data is not None and type(open_library_data) == pd.DataFrame:
            open_library_response = open_library_data[["name", "work_count"]]
            return open_library_response

        return "open library api has no data"

    except Exception as e:
        print(str(e))
        return "open library api error"


def call_itunes_api(search_term: str) -> tuple[int, int]:

    try:
        itunes_full_data = search_podcasts(search_term)

        if itunes_full_data is None:
            return 0, 0

        total_appearances, unique_podcast_count = find_podcast_appearances(itunes_full_data)
        return total_appearances, unique_podcast_count
    
    except Exception as e:
        print(str(e))
        return 0, 0
