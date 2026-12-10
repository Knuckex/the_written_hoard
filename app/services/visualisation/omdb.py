import matplotlib.pyplot as plt
import plotly.express as px
import pandas as pd
import numpy as np

from matplotlib.figure import Figure

def create_rating_comparison(films: pd.DataFrame) -> Figure:
    """input films dataframe, return a bar chart figure"""

    #films comes in sorted by year, ascending
    top_5 = films.tail(5)
    
    x = top_5["Title"]
    y = pd.to_numeric(top_5["imdbRating"], downcast="float")

    fig = Figure(figsize=(10,8))
    ax = fig.subplots()

    ax.set_xticklabels(top_5["Title"], rotation=10, ha='right', fontsize=8)
    ax.bar(x=x, height=y)
    ax.set_ylim(0, 10)
    ax.set_title("IMDB Ratings")

    return fig