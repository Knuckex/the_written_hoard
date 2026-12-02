import matplotlib.pyplot as plt
import plotly.express as px
import pandas as pd
import numpy as np

from matplotlib.figure import Figure

def create_rating_comparison(films: pd.DataFrame) -> Figure:

    #TODO order ratings 
    x = films["Title"]
    y = films["imdbRating"]

    fig = Figure()
    ax = fig.subplots()
    ax.bar(x=x, height=y)
    ax.set_title("IMDB Ratings")

    return fig
