import numpy as np
import pandas as pd
import plotly.graph_objects as go


def calcular_entropia_rolling(data, window=30):

    entropies = []

    states = data["Hidden_State"]


    for i in range(window, len(states)):

        window_states = states.iloc[i-window:i]

        probabilities = (
            window_states
            .value_counts(normalize=True)
        )

        entropy = -np.sum(
            probabilities * np.log2(probabilities)
        )

        entropies.append(entropy)


    entropy_series = pd.Series(
        entropies,
        index=data.index[window:]
    )

    return entropy_series


def crear_grafico_entropia(entropy_series, ticker):

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=entropy_series.index,

            y=entropy_series,

            mode="lines",

            name="Rolling Entropy"
        )
    )

    fig.update_layout(

        template="plotly_dark",

        title={
            "text": f"{ticker} Dynamic Market Entropy",
            "x": 0.5
        },

        xaxis_title="Date",

        yaxis_title="Entropy",

        height=600
    )

    return fig






