import matplotlib.pyplot as plt
import plotly.express as px
import pandas as pd
import numpy as np

from matplotlib.figure import Figure

def create_bar_chart(poet_data: pd.DataFrame) -> Figure:
    """Input a dataframe and return a bar chart"""

    x = poet_data["name"]
    y = poet_data["poem_count"]

    fig = Figure()
    ax = fig.subplots()
    ax.bar(x=x, height=y)
    ax.set_title("Poem Count")

    return fig