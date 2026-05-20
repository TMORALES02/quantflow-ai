import streamlit as st
import numpy as np
import plotly.graph_objects as go
import pandas as pd
from scipy.stats import norm


def calcular_estadisticas_distribucion(returns):

    stats = {

        "mean": round(
            returns.mean(),
            6
        ),

        "std": round(
            returns.std(),
            6
        ),

        "skewness": round(
            returns.skew(),
            2
        ),

        "kurtosis": round(
            returns.kurtosis(),
            2
        )

    }

    return stats


def mostrar_estadisticas_distribucion(stats):

    st.subheader("Distribution Statistics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Mean Return",
        stats["mean"]
    )

    col2.metric(
        "Volatility",
        stats["std"]
    )

    col3.metric(
        "Skewness",
        stats["skewness"]
    )

    col4.metric(
        "Kurtosis",
        stats["kurtosis"]
    )


def crear_grafico_distribucion(returns, ticker):

    mu = returns.mean()

    sigma = returns.std()

    x = np.linspace(
        returns.min(),
        returns.max(),
        100
    )

    normal_dist = norm.pdf(
        x,
        mu,
        sigma
    )

    fig = go.Figure()

    fig.add_trace(
        go.Histogram(
            x=returns,
            histnorm="probability density",
            nbinsx=60,
            name="Market Returns",
            opacity=0.75
        )
    )

    fig.add_trace(
        go.Scatter(
            x=x,
            y=normal_dist,
            mode="lines",
            name="Normal Distribution",
            line=dict(
                width=3,
                color="red"
            )
        )
    )

    fig.update_layout(
        template="plotly_dark",

        title={
            "text": f"{ticker} Return Distribution",
            "x": 0.5
        },

        xaxis_title="Returns",
        yaxis_title="Density",

        hovermode="x unified",

        height=600
    )

    return fig


def detectar_regimen_volatilidad(data):

    current_volatility = (
        data["Volatility"].iloc[-1]
    )

    low_threshold = (
        data["Volatility"]
        .quantile(0.20)
    )

    high_threshold = (
        data["Volatility"]
        .quantile(0.80)
    )

    if current_volatility <= low_threshold:

        regime = "Low Volatility Regime"

    elif current_volatility >= high_threshold:

        regime = "High Volatility Regime"

    else:

        regime = "Normal Volatility Regime"

    return {

        "current_volatility": round(
            current_volatility * 100,
            2
        ),

        "low_threshold": round(
            low_threshold * 100,
            2
        ),

        "high_threshold": round(
            high_threshold * 100,
            2
        ),

        "regime": regime
    }


def mostrar_regimen_volatilidad(regime_data):

    st.subheader("Market Regime Detection")

    st.metric(
        "Current Regime",
        regime_data["regime"]
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Current Volatility",
        f"{regime_data['current_volatility']}%"
    )

    col2.metric(
        "Low Vol Threshold",
        f"{regime_data['low_threshold']}%"
    )

    col3.metric(
        "High Vol Threshold",
        f"{regime_data['high_threshold']}%"
    )


def clasificar_regimenes_historicos(data):

    low_threshold = (
        data["Volatility"]
        .quantile(0.20)
    )

    high_threshold = (
        data["Volatility"]
        .quantile(0.80)
    )

    regime_labels = []

    for vol in data["Volatility"]:

        if pd.isna(vol):

            regime_labels.append(None)

        elif vol <= low_threshold:

            regime_labels.append(
                "Low Volatility"
            )

        elif vol >= high_threshold:

            regime_labels.append(
                "High Volatility"
            )

        else:

            regime_labels.append(
                "Normal Volatility"
            )

    data["Volatility_Regime"] = regime_labels

    return data

def crear_grafico_regimenes(data, ticker):
    
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["Volatility"],
            mode="lines",

            name="Volatility",

            line=dict(
                width=2,
                color="cyan"
            )
        )
    )
    colors = {

        "Low Volatility": "green",

        "Normal Volatility": "yellow",

        "High Volatility": "red"
    }

    for regime, color in colors.items():

        regime_data = data[
            data["Volatility_Regime"] == regime
        ]

        fig.add_trace(
            go.Scatter(
                x=regime_data.index,

                y=regime_data["Volatility"],

                mode="markers",

                name=regime,

                marker=dict(
                    size=6,
                    color=color
                )
            )
        )
    fig.update_layout(

        template="plotly_dark",

        title={
            "text": f"{ticker} Volatility Regime Timeline",
            "x": 0.5
        },

        xaxis_title="Date",

        yaxis_title="Volatility",

        hovermode="x unified",

        height=600,

        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),

        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )
    return fig

def calcular_matriz_transicion(data):

    regimes = (
        data["Volatility_Regime"]
        .dropna()
        .tolist()
    )

    current_regimes = regimes[:-1]

    next_regimes = regimes[1:]

    transition_counts = pd.crosstab(
        pd.Series(current_regimes),
        pd.Series(next_regimes),
        normalize="index"
    )

    transition_matrix = (
        transition_counts * 100
    ).round(2)

    return transition_matrix

def mostrar_matriz_transicion(matrix):

    st.subheader(
        "Regime Transition Probabilities"
    )

    st.dataframe(matrix)

def crear_heatmap_transiciones(matrix):

    fig = go.Figure(

        data=go.Heatmap(

            z=matrix.values,

            x=matrix.columns,

            y=matrix.index,

            text=matrix.values,

            texttemplate="%{text:.2f}%",

            textfont={"size": 14},

            colorscale="RdYlBu_r",

            colorbar=dict(
                title="Probability %"
            )
        )
    )

    fig.update_layout(

        template="plotly_dark",

        title={
            "text": "Market Regime Transition Heatmap",
            "x": 0.5
        },

        xaxis_title="Next Regime",

        yaxis_title="Current Regime",

        height=600
    )

    return fig

def calcular_duracion_regimenes(data):

    regimes = (
        data["Volatility_Regime"]
        .dropna()
        .tolist()
    )

    durations = {}

    current_regime = regimes[0]

    current_duration = 1

    for regime in regimes[1:]:

        if regime == current_regime:

            current_duration += 1

        else:

            if current_regime not in durations:

                durations[current_regime] = []

            durations[current_regime].append(
                current_duration
            )

            current_regime = regime

            current_duration = 1

    if current_regime not in durations:

        durations[current_regime] = []

    durations[current_regime].append(
        current_duration
    )

    avg_durations = {}

    for regime, values in durations.items():

        avg_durations[regime] = round(
            sum(values) / len(values),
            2
        )

    return avg_durations

def mostrar_duracion_regimenes(avg_durations):

    st.subheader(
        "Average Regime Duration"
    )

    cols = st.columns(
        len(avg_durations)
    )

    for col, (regime, duration) in zip(
        cols,
        avg_durations.items()
    ):

        col.metric(
            regime,
            f"{duration} days"
        )

def calcular_entropia_transicion(transition_matrix):

    probabilities = (
        transition_matrix.values / 100
    )

    probabilities = probabilities[
        probabilities > 0
    ]

    entropy = -np.sum(
        probabilities * np.log2(probabilities)
    )

    entropy = round(entropy, 4)

    return entropy

def mostrar_entropia(entropy):

    st.subheader(
        "Market Transition Entropy"
    )

    st.metric(
        "Entropy",
        entropy
    )


