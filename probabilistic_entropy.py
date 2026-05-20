import numpy as np
import pandas as pd
import plotly.graph_objects as go


def calcular_entropia_probabilistica(model, data, scaler):

    X = data[[

    "Returns",
    "Volatility",
    "Momentum"

    ]].values

    X_scaled = scaler.transform(X)

    probabilities = model.predict_proba(X_scaled)

    entropy_values = []

    for probs in probabilities:

        entropy = -np.sum(

            probs * np.log2(
                probs + 1e-10
            )

        )

        entropy_values.append(entropy)

    entropy_series = pd.Series(

        entropy_values,
        index=data.index

    )

    return entropy_series


def crear_grafico_entropia_probabilistica(entropy_series, ticker):

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=entropy_series.index,

            y=entropy_series,

            mode="lines",

            name="Probabilistic Entropy"

        )

    )

    fig.update_layout(

        template="plotly_dark",

        title={

            "text":
            f"{ticker} Probabilistic Regime Entropy",

            "x": 0.5
        },

        xaxis_title="Date",

        yaxis_title="Entropy",

        height=600
    )

    return fig