from flask import current_app
import pandas as pd

def search_poets(poet: str) -> pd.DataFrame | str:
    """Search poets by name, return details as a dataframe"""

    api = current_app.extensions["poetrydb_api"]
    data = api.get_json(
        f"{current_app.config["POETRYDB_AUTHOR_SEARCH"]}/{poet}/info"
    )

    #this api also returns an error wrapped in a 200 code, 
    if "status" in data:
        if data["status"] == "404":
            return f"{poet} Not Found"
        elif data["status"].startswith("4"):
            return f"error code {data["status"]} returned"
        elif data["status"].startswith("5"):
            return f"server error {data["status"]} returned"

    df = pd.DataFrame(data)

    poet_data = df[["name",
                      "born",
                      "died",
                      "poem_count"]]
    
    return poet_data

def search_poem(title: str):
    """Input title, parse json response and return poem"""

    api = current_app.extensions["poetrydb_api"]
    data = api.get_json(
        f"{current_app.config["POETRYDB_TITLE_SEARCH"]}/{title}"
    )


def append_poet_data(poet_data: list[pd.DataFrame]):
    """Input dataframe array, merge dataframes together"""

    try:
        if len(poet_data) == 1:
            return poet_data[0]
        if len(poet_data) > 1:
            combined_data = pd.concat(poet_data)
            return combined_data
        else:
            raise IndexError
    except IndexError:
        print("poet_data list is empty!") 