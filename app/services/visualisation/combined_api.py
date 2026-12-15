import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from matplotlib.figure import Figure

def create_combined_chart(api_results: pd.DataFrame) -> Figure:

    #there's only 1 row, but getting the row lets us treat the data as a series,
    # which is how we're going to display the chart as intended
    data_to_display = api_results.iloc[0]

    fig = Figure()
    ax = fig.subplots()

    x = data_to_display.index
    y = data_to_display.values
    y = np.asarray(y)

    ax.set_xticklabels(labels=x, rotation=10, fontsize=8)
    ax.bar(x=x, height=y)
    ax.set_title("Output by Medium")

    return fig
    
    