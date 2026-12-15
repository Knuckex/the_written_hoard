import pandas as pd
import matplotlib.pyplot as plt

from matplotlib.figure import Figure

def create_combined_chart(api_results: pd.DataFrame) -> Figure:

    #there's only 1 row, but getting the row lets us treat the data as a series,
    # which is how we're going to display the chart as intended
    data_to_display = api_results.iloc[0]

    fig = Figure()
    ax = fig.subplots()

    ax.plot(kind='barh')
    ax.set_xticklabels(data_to_display.values, fontsize=9)
    ax.set_ylabel("Count")
    ax.set_title("Output by Medium")

    return fig
    
    